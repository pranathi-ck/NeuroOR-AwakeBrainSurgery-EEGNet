# Dataset Information

## 1. Dataset Overview

NeuraX uses the EEG During Mental Arithmetic Tasks (EEGMAT) dataset, publicly available through PhysioNet.

The dataset contains EEG recordings collected during resting-state and mental arithmetic conditions.

**Dataset source:** PhysioNet

**Dataset link:** https://physionet.org/content/eegmat/1.0.0/

**Dataset DOI:** https://doi.org/10.13026/C2JQ1P

## 2. Dataset Characteristics

| Parameter | Description |
|---|---|
| Dataset | EEGMAT |
| Sampling Frequency | 500 Hz |
| EEG Channels Retained | 19 |
| Epoch Duration | 4 seconds |
| Samples per Epoch | 2,000 per channel |
| Classification Classes | 2 |
| Total Clean Epochs | 2,000 |

## 3. Classification Labels

The project uses two classification labels:

- **Class 0 – Resting:** Baseline resting EEG.
- **Class 1 – Mental Arithmetic:** EEG recorded during mental arithmetic tasks.

The classification task investigates differences between resting and active mental arithmetic EEG patterns.

## 4. Preprocessing

The dataset undergoes the following preprocessing steps:

1. Selection of 19 EEG channels.
2. Zero-phase FIR bandpass filtering from 0.5–45 Hz.
3. 50 Hz notch filtering.
4. Segmentation into non-overlapping four-second epochs.
5. Artifact screening using a peak-to-peak amplitude threshold of 228.93 µV.

After artifact screening, 2,000 clean epochs are retained for the reported experiments.

## 5. Dataset Splitting

According to the technical evaluation report, the dataset is divided into:

- 27 participants for training and validation.
- 7 participants for held-out testing.

The reported test set contains 420 epochs.

The participant-wise split should be verified against the actual splitting script before the results are considered independently reproducible.

## 6. Dataset Access

The original EEGMAT dataset can be accessed directly through PhysioNet.

Users should download the dataset from its official source and follow its licensing and attribution requirements.

The raw dataset is not duplicated in this repository.

## 7. Dataset Usage

The EEGMAT dataset is used for experimental research and development of machine learning and deep learning approaches for EEG classification.

The project does not use this dataset as clinical evidence for surgical cognitive-state monitoring.
