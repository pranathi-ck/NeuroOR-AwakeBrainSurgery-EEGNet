
from pathlib import Path
import numpy as np
import pandas as pd
import mne

# ==========================================
# 1. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_PATH = PROJECT_ROOT / "dataset"
PROCESSED_PATH = PROJECT_ROOT / "processed"

PROCESSED_PATH.mkdir(exist_ok=True)

# ==========================================
# 2. CONFIGURATION
# ==========================================

FS = 500                  # Sampling frequency
EPOCH_DURATION = 4         # Seconds
SAMPLES_PER_EPOCH = FS * EPOCH_DURATION

# The 19 scalp EEG channels
EEG_CHANNELS = [
    "EEG Fp1", "EEG Fp2",
    "EEG F3", "EEG F4",
    "EEG F7", "EEG F8",
    "EEG T3", "EEG T4",
    "EEG C3", "EEG C4",
    "EEG T5", "EEG T6",
    "EEG P3", "EEG P4",
    "EEG O1", "EEG O2",
    "EEG Fz", "EEG Cz", "EEG Pz"
]

# ==========================================
# 3. FIND RECORDINGS
# ==========================================

edf_files = list(DATASET_PATH.rglob("*.edf"))

subjects = {}

for file in edf_files:

    stem = file.stem

    if stem.endswith("_1"):
        subject = stem[:-2]
        subjects.setdefault(subject, {})["rest"] = file

    elif stem.endswith("_2"):
        subject = stem[:-2]
        subjects.setdefault(subject, {})["task"] = file

# Keep only complete pairs
subjects = {
    subject: files
    for subject, files in subjects.items()
    if "rest" in files and "task" in files
}

print("Complete subjects found:", len(subjects))

# ==========================================
# 4. EXTRACT EEG EPOCHS
# ==========================================

all_epochs = []
all_labels = []
all_subjects = []

for subject, files in sorted(subjects.items()):

    print(f"\nProcessing {subject}")

    for condition, filepath in files.items():

        print("Loading:", filepath.name)

        raw = mne.io.read_raw_edf(
            filepath,
            preload=True,
            verbose=False
        )

        # Verify channel availability
        missing_channels = [
            ch for ch in EEG_CHANNELS
            if ch not in raw.ch_names
        ]

        if missing_channels:
            print("Missing channels:", missing_channels)
            print("Skipping:", filepath.name)
            continue

        # Select the 19 EEG channels in a consistent order
        raw.pick(EEG_CHANNELS)

        # Verify sampling rate
        if raw.info["sfreq"] != FS:
            print("Unexpected sampling rate:", raw.info["sfreq"])
            print("Skipping:", filepath.name)
            continue

        # Obtain EEG data
        data = raw.get_data()

        # Shape: channels x samples
        n_samples = data.shape[1]

        # Number of complete 4-second epochs
        n_epochs = n_samples // SAMPLES_PER_EPOCH

        # Ignore incomplete trailing epoch
        data = data[:, :n_epochs * SAMPLES_PER_EPOCH]

        # Convert to:
        # epochs x channels x samples
        data = data.reshape(
            len(EEG_CHANNELS),
            n_epochs,
            SAMPLES_PER_EPOCH
        )

        data = np.transpose(data, (1, 0, 2))

        # Assign labels
        if condition == "rest":
            label = 0
        else:
            label = 1

        all_epochs.extend(data)
        all_labels.extend([label] * n_epochs)
        all_subjects.extend([subject] * n_epochs)

        print("Condition:", condition)
        print("Epochs extracted:", n_epochs)
        print("Epoch shape:", data.shape)

# ==========================================
# 5. CONVERT TO NUMPY
# ==========================================

X = np.asarray(all_epochs, dtype=np.float32)

y = np.asarray(all_labels, dtype=np.int64)

subject_ids = np.asarray(all_subjects)

print("\n====================================")
print("FINAL DATASET")
print("====================================")

print("X shape:", X.shape)
print("y shape:", y.shape)
print("Subject IDs shape:", subject_ids.shape)

print("REST epochs:", np.sum(y == 0))
print("ARITHMETIC epochs:", np.sum(y == 1))

print("Unique subjects:", len(np.unique(subject_ids)))

# ==========================================
# 6. SAVE DATASET
# ==========================================

output_file = PROCESSED_PATH / "eeg_epochs.npz"

np.savez_compressed(
    output_file,
    X=X,
    y=y,
    subject_ids=subject_ids,
    channel_names=np.array(EEG_CHANNELS),
    sampling_rate=FS,
    epoch_duration=EPOCH_DURATION
)

print("\nDataset saved to:", output_file)

# ==========================================
# 7. SAVE SUMMARY
# ==========================================

summary = pd.DataFrame({
    "subject": subject_ids,
    "label": y
})

summary = summary.groupby(
    ["subject", "label"]
).size().reset_index(name="epoch_count")

summary.to_csv(
    PROCESSED_PATH / "epoch_summary.csv",
    index=False
)

print("Summary saved.")
print("\nPREPROCESSING COMPLETED.")
