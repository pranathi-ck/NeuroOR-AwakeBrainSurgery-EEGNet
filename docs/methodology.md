# Methodology

## 1. Dataset Description

NeuraX uses the EEG During Mental Arithmetic Tasks (EEGMAT) dataset obtained from PhysioNet. The dataset contains EEG recordings collected during resting-state and mental arithmetic conditions.

The project focuses on distinguishing two cognitive states:

- **Class 0 – Resting:** EEG recorded during baseline resting conditions.
- **Class 1 – Mental Arithmetic:** EEG recorded while participants perform mental arithmetic tasks.

The recordings are sampled at 500 Hz, and 19 scalp EEG channels are retained for analysis.

## 2. EEG Preprocessing

The continuous EEG recordings undergo preprocessing to reduce noise and prepare the signals for classification.

The preprocessing pipeline consists of the following steps:

1. **Channel Selection:** Retention of 19 scalp EEG channels.
2. **Bandpass Filtering:** A zero-phase FIR bandpass filter with a frequency range of 0.5–45 Hz is applied to retain relevant EEG frequency components.
3. **Notch Filtering:** A 50 Hz notch filter is applied to suppress power-line interference.
4. **Epoch Segmentation:** Continuous EEG signals are divided into non-overlapping four-second epochs.
5. **Artifact Screening:** Epochs with peak-to-peak amplitudes exceeding 228.93 µV are flagged for artifact rejection.

At a sampling frequency of 500 Hz, each four-second epoch contains 2,000 samples per channel.

After artifact screening, 2,000 clean epochs are retained for the reported experiments.

## 3. Dataset Splitting and Normalization

The dataset is divided into training, validation and testing subsets.

The technical evaluation report describes a participant-wise split involving:

- 27 participants for training and validation.
- 7 participants for independent testing.
- 1,580 training/validation epochs.
- 420 held-out testing epochs.

Channel-wise Z-score normalization is applied using statistics calculated from the training data.

\[
Z = \frac{X-\mu_{\text{train}}}{\sigma_{\text{train}}}
\]

This ensures that normalization statistics from the training data are reused during validation and testing.

The participant lists and splitting implementation should be verified to ensure that no participant appears in both training and testing sets.

## 4. EEG Classification Models

Three machine learning approaches are explored for distinguishing resting EEG from mental arithmetic EEG.

### 4.1 EEGNet

EEGNet is a compact convolutional neural network designed for EEG signal classification.

The model uses the following main operations:

- **Temporal Convolution:** Extracts temporal patterns from EEG signals.
- **Depthwise Spatial Convolution:** Learns spatial relationships between EEG channels.
- **Separable Convolution:** Efficiently extracts and combines relevant features.
- **Dropout:** Helps reduce overfitting.
- **MaxNorm Constraints:** Restricts model weight magnitudes.

The model is implemented using TensorFlow/Keras.

Class weights based on inverse class frequencies are used to address class imbalance during training.

The trained model produces a probability estimate for the mental arithmetic class for each four-second EEG epoch.

### 4.2 Support Vector Machine (SVM)

An SVM-based classification approach is also explored to distinguish resting and mental arithmetic EEG.

The SVM implementation and its evaluation are documented in the corresponding model notebook and results files.

### 4.3 Random Forest

A Random Forest classifier is explored as another machine learning approach for EEG classification.

Its implementation is documented in the corresponding Random Forest notebook.

The three approaches provide a basis for comparing deep learning and conventional machine learning methods.

## 5. Model Evaluation

The EEGNet model is evaluated using 420 epochs from seven held-out participants, as described in the technical evaluation report.

The reported performance metrics include:

- Overall accuracy
- Weighted precision
- Weighted recall
- Weighted F1-score
- Macro F1-score
- Class-wise recall

A confusion matrix is also used to examine classification performance for resting and mental arithmetic conditions.

The reported overall EEGNet test accuracy is 84.29%.

The SVM evaluation results are provided separately in the results directory.

## 6. Recorded EEG Session Replay Dashboard

A Streamlit-based dashboard is developed to demonstrate model inference using prepared EEG recordings.

The dashboard processes recorded EEG windows and displays the model-derived cognitive-state prediction.

Its main functions include:

- Replaying prepared EEG sessions.
- Displaying the predicted mental arithmetic probability.
- Presenting the estimated cognitive state.
- Smoothing predictions across three consecutive four-second windows.
- Displaying advisory messages based on the predicted state.

The prediction thresholds used in the demonstration are:

| Model probability | Displayed state |
|---|---|
| 0.60 or above | Engaged |
| 0.40 or below | Not engaged |
| Between 0.40 and 0.60 | Uncertain |

These thresholds are demonstration settings and are not clinically validated decision thresholds.

Task Pass/Fail information is supplied separately and is not predicted by the EEGNet model.

## 7. ESP32 Hardware Indicator

An optional ESP32-based hardware indicator is designed to display the predicted state through three LEDs.

The dashboard communicates with the ESP32 through USB serial communication at 115200 baud.

The LED connections are:

| LED | GPIO pin | Displayed state |
|---|---|---|
| Green | GPIO 25 | Engaged |
| Blue | GPIO 26 | Uncertain |
| Red | GPIO 27 | Not engaged |

A separate serial command, `O`, is used to turn off all LEDs when no task is running.

## 8. System Limitations

The current implementation is a research and demonstration prototype.

- The dashboard uses recorded EEG sessions rather than live EEG acquisition.
- Mental arithmetic is used as a proxy for cognitive engagement.
- The dataset consists of recordings from healthy, awake participants.
- The system has not been validated in an operating-room environment.
- Task outcomes and certain advisory scenarios are simulated.
- The model has not been clinically validated.

Therefore, NeuraX is intended for experimental research and demonstration purposes and must not be used to guide patient care or surgical decisions.
