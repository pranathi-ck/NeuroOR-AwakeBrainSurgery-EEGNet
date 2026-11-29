
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

# ==========================================
# 1. PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_ROOT / "processed" / "eeg_epochs_screened.npz"
OUTPUT_PATH = PROJECT_ROOT / "processed"

# ==========================================
# 2. LOAD SCREENED DATASET
# ==========================================

data = np.load(DATA_PATH)

X = data["X"]
y = data["y"]
subject_ids = data["subject_ids"]
channel_names = data["channel_names"]

print("=" * 60)
print("PARTICIPANT-WISE DATASET SPLITTING")
print("=" * 60)

print("Dataset shape:", X.shape)
print("Labels shape:", y.shape)
print("Participants:", len(np.unique(subject_ids)))

# ==========================================
# 3. SPLIT BY PARTICIPANT
# ==========================================

splitter = GroupShuffleSplit(
    n_splits=1,
    test_size=0.20,
    random_state=42
)

train_idx, test_idx = next(
    splitter.split(X, y, groups=subject_ids)
)

X_train = X[train_idx]
y_train = y[train_idx]
subjects_train = subject_ids[train_idx]

X_test = X[test_idx]
y_test = y[test_idx]
subjects_test = subject_ids[test_idx]

# ==========================================
# 4. VERIFY SUBJECT SEPARATION
# ==========================================

train_subject_set = set(subjects_train)
test_subject_set = set(subjects_test)

print("\nTRAINING PARTICIPANTS:")
print(sorted(train_subject_set))

print("\nTEST PARTICIPANTS:")
print(sorted(test_subject_set))

overlap = train_subject_set.intersection(test_subject_set)

print("\nParticipant overlap:", overlap)

if len(overlap) != 0:
    raise RuntimeError("Participant leakage detected!")

print("No participant leakage detected.")

# ==========================================
# 5. DATASET SUMMARY
# ==========================================

print("\n" + "=" * 60)
print("SPLIT SUMMARY")
print("=" * 60)

print("Training epochs:", len(X_train))
print("Testing epochs:", len(X_test))

print("Training participants:", len(train_subject_set))
print("Testing participants:", len(test_subject_set))

print("\nTRAINING CLASS DISTRIBUTION")

print(
    pd.Series(y_train)
    .value_counts()
    .sort_index()
    .rename(index={0: "REST", 1: "ARITHMETIC"})
)

print("\nTEST CLASS DISTRIBUTION")

print(
    pd.Series(y_test)
    .value_counts()
    .sort_index()
    .rename(index={0: "REST", 1: "ARITHMETIC"})
)

# ==========================================
# 6. SAVE TRAINING DATA
# ==========================================

np.savez_compressed(
    OUTPUT_PATH / "eeg_train.npz",
    X=X_train,
    y=y_train,
    subject_ids=subjects_train,
    channel_names=channel_names
)

# ==========================================
# 7. SAVE TESTING DATA
# ==========================================

np.savez_compressed(
    OUTPUT_PATH / "eeg_test.npz",
    X=X_test,
    y=y_test,
    subject_ids=subjects_test,
    channel_names=channel_names
)

# ==========================================
# 8. SAVE PARTICIPANT SPLIT RECORD
# ==========================================

split_record = pd.DataFrame({
    "subject": sorted(train_subject_set)
    + sorted(test_subject_set),

    "split": (
        ["TRAIN"] * len(train_subject_set)
        + ["TEST"] * len(test_subject_set)
    )
})

split_record.to_csv(
    PROJECT_ROOT / "results" / "participant_split.csv",
    index=False
)

# ==========================================
# 9. FINAL CHECK
# ==========================================

print("\n" + "=" * 60)
print("DATASET SPLITTING COMPLETED")
print("=" * 60)

print("Training file:")
print(OUTPUT_PATH / "eeg_train.npz")

print("Testing file:")
print(OUTPUT_PATH / "eeg_test.npz")

print("Split record:")
print(PROJECT_ROOT / "results" / "participant_split.csv")
