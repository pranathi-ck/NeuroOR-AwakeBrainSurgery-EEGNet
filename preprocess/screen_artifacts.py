
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. PATHS AND LOAD DATA
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_ROOT / "processed" / "eeg_epochs.npz"
RESULTS_PATH = PROJECT_ROOT / "results"
PROCESSED_PATH = PROJECT_ROOT / "processed"

RESULTS_PATH.mkdir(exist_ok=True)

data = np.load(DATA_PATH)

X = data["X"]
y = data["y"]
subject_ids = data["subject_ids"]
channel_names = data["channel_names"]

# ==========================================
# 2. ARTIFACT SCREENING
# ==========================================

THRESHOLD_UV = 250

# Convert volts to microvolts
X_uV = X * 1e6

# Peak-to-peak amplitude per channel
channel_ptp = np.ptp(X_uV, axis=2)

# Maximum peak-to-peak amplitude across channels
epoch_max_ptp = channel_ptp.max(axis=1)

# Flag epochs exceeding the threshold
artifact_mask = epoch_max_ptp > THRESHOLD_UV

retain_mask = ~artifact_mask

# ==========================================
# 3. SUMMARY
# ==========================================

print("=" * 60)
print("ARTIFACT SCREENING SUMMARY")
print("=" * 60)

print("Total epochs:", len(X))
print("Threshold:", THRESHOLD_UV, "uV")

print("Flagged epochs:", artifact_mask.sum())
print("Retained epochs:", retain_mask.sum())

print(
    "Percentage flagged:",
    round(100 * artifact_mask.sum() / len(X), 2),
    "%"
)

# ==========================================
# 4. CLASS-WISE SUMMARY
# ==========================================

class_names = {
    0: "REST",
    1: "ARITHMETIC"
}

for label in np.unique(y):

    class_mask = y == label

    total = class_mask.sum()
    flagged = (class_mask & artifact_mask).sum()
    retained = (class_mask & retain_mask).sum()

    print("\nClass:", class_names.get(label, str(label)))
    print("Total:", total)
    print("Flagged:", flagged)
    print("Retained:", retained)

# ==========================================
# 5. SUBJECT-WISE SUMMARY
# ==========================================

report = pd.DataFrame({
    "subject": subject_ids,
    "label": y,
    "max_ptp_uV": epoch_max_ptp,
    "flagged": artifact_mask
})

subject_summary = report.groupby("subject").agg(
    total_epochs=("flagged", "size"),
    flagged_epochs=("flagged", "sum")
)

subject_summary["retained_epochs"] = (
    subject_summary["total_epochs"]
    - subject_summary["flagged_epochs"]
)

subject_summary.to_csv(
    RESULTS_PATH / "artifact_subject_summary.csv"
)

print("\nSUBJECT-WISE SCREENING")
print(subject_summary.to_string())

# ==========================================
# 6. SAVE FLAGGED EPOCH REPORT
# ==========================================

report.to_csv(
    RESULTS_PATH / "artifact_screening_all_epochs.csv",
    index=False
)

flagged_report = report[artifact_mask].sort_values(
    "max_ptp_uV",
    ascending=False
)

flagged_report.to_csv(
    RESULTS_PATH / "flagged_epochs.csv",
    index=False
)

# ==========================================
# 7. SAVE SCREENED DATASET
# ==========================================

X_screened = X[retain_mask]
y_screened = y[retain_mask]
subjects_screened = subject_ids[retain_mask]

np.savez_compressed(
    PROCESSED_PATH / "eeg_epochs_screened.npz",
    X=X_screened,
    y=y_screened,
    subject_ids=subjects_screened,
    channel_names=channel_names
)

print("\nScreened dataset shape:", X_screened.shape)
print("Screened labels shape:", y_screened.shape)

# ==========================================
# 8. VISUALIZE RETAINED DISTRIBUTION
# ==========================================

plt.figure(figsize=(10, 6))

plt.hist(
    epoch_max_ptp[retain_mask],
    bins=40
)

plt.axvline(
    THRESHOLD_UV,
    linestyle="--",
    label=f"Screening threshold: {THRESHOLD_UV} uV"
)

plt.xlabel("Maximum channel peak-to-peak amplitude (uV)")
plt.ylabel("Number of epochs")

plt.title("Amplitude Distribution After Artifact Screening")

plt.legend()
plt.tight_layout()

plt.savefig(
    RESULTS_PATH / "screened_amplitude_distribution.png",
    dpi=300
)

plt.show()

# ==========================================
# 9. COMPLETION
# ==========================================

print("\n" + "=" * 60)
print("SCREENING COMPLETED")
print("=" * 60)

print("Saved dataset:")
print(PROCESSED_PATH / "eeg_epochs_screened.npz")

print("Reports saved in:")
print(RESULTS_PATH)
