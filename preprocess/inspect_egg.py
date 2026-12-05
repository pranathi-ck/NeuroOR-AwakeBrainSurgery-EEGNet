# ==========================================================
# NeuroTremor
# STEP 2: EEG SIGNAL INSPECTION
# ==========================================================

from pathlib import Path
import mne
import numpy as np
import pandas as pd

# ----------------------------------------------------------
# 1. Locate project and dataset
# ----------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_ROOT / "dataset"

edf_files = sorted(
    DATASET_PATH.rglob("*.edf"),
    key=lambda p: p.name.lower()
)

# Find first complete pair
rest_file = next(
    (f for f in edf_files if f.stem.lower().endswith("_1")),
    None
)

task_file = None

if rest_file is not None:
    expected_name = rest_file.stem[:-2] + "_2.edf"

    task_file = next(
        (f for f in edf_files if f.name.lower() == expected_name.lower()),
        None
    )

if rest_file is None or task_file is None:
    raise FileNotFoundError("Could not find a complete EDF pair.")

print("REST file:", rest_file.name)
print("TASK file:", task_file.name)

# ----------------------------------------------------------
# 2. Load recordings
# ----------------------------------------------------------

rest_raw = mne.io.read_raw_edf(
    rest_file,
    preload=True,
    verbose=False
)

task_raw = mne.io.read_raw_edf(
    task_file,
    preload=True,
    verbose=False
)

# ----------------------------------------------------------
# 3. Inspect recording information
# ----------------------------------------------------------

def inspect_recording(raw, title):

    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    print("Sampling frequency:", raw.info["sfreq"], "Hz")
    print("Number of channels:", len(raw.ch_names))
    print("Duration:", round(raw.times[-1], 2), "seconds")

    print("\nChannel names:")
    print(raw.ch_names)

    print("\nChannel types:")
    print(raw.get_channel_types())

    data = raw.get_data()

    print("\nSignal shape:", data.shape)

    print("Maximum absolute amplitude:",
          np.max(np.abs(data)))

    print("Mean amplitude:",
          np.mean(data))

    print("Standard deviation:",
          np.std(data))

    print("Signal values returned by MNE are in volts.")

# Inspect both recordings
inspect_recording(rest_raw, "BACKGROUND EEG")
inspect_recording(task_raw, "MENTAL ARITHMETIC EEG")

# ----------------------------------------------------------
# 4. Plot EEG waveforms
# ----------------------------------------------------------

rest_raw.plot(
    duration=10,
    n_channels=min(21, len(rest_raw.ch_names)),
    scalings="auto"
)

task_raw.plot(
    duration=10,
    n_channels=min(21, len(task_raw.ch_names)),
    scalings="auto"
)

# ----------------------------------------------------------
# 5. Plot frequency spectrum
# ----------------------------------------------------------

rest_psd = rest_raw.compute_psd(
    method="welch",
    fmin=0,
    fmax=60
)

rest_psd.plot()

task_psd = task_raw.compute_psd(
    method="welch",
    fmin=0,
    fmax=60
)

task_psd.plot()

# ----------------------------------------------------------
# 6. Inspect subject metadata CSV
# ----------------------------------------------------------

csv_files = list(DATASET_PATH.rglob("subject-info.csv"))

if csv_files:

    csv_file = csv_files[0]

    print("\n" + "=" * 60)
    print("SUBJECT METADATA")
    print("=" * 60)

    print("CSV file:", csv_file)

    metadata = pd.read_csv(csv_file)

    print("\nColumns:")
    print(metadata.columns.tolist())

    print("\nFirst rows:")
    print(metadata.head())

    print("\nDataset shape:")
    print(metadata.shape)

else:

    print("\nsubject-info.csv was not found.")

print("\nEEG INSPECTION COMPLETED.")
