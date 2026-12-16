# NeuraX
### EEG-Based Cognitive State Monitoring Using Deep Learning

## 1. Project Overview

NeuraX is a research and demonstration prototype that explores EEG-based cognitive state classification using deep learning. It uses electroencephalography (EEG) signals to distinguish resting-state activity from active mental arithmetic activity and presents model predictions through an interactive Streamlit dashboard.

The project explores the potential of EEG signal processing and machine learning for cognitive state monitoring, with a broader research motivation of investigating EEG-based monitoring applications in healthcare.

## 2. Problem Statement

Changes in cognitive activity can be reflected in EEG signals. Analysing these signals can help investigate patterns associated with different cognitive states.

NeuraX explores the classification of resting and mental arithmetic EEG activity using deep learning, with the objective of developing a prototype for visualizing model-derived cognitive state estimates.

## 3. Project Objectives

- Process and analyse EEG signals from the EEGMAT dataset.
- Develop an EEGNet-based deep learning classification model.
- Compare deep learning with traditional machine learning approaches.
- Visualize model predictions through an interactive Streamlit dashboard.
- Explore an optional ESP32-based visual indicator for displaying classification output.

## 4. Dataset and Methodology

### Dataset

The project uses the **EEG During Mental Arithmetic Tasks (EEGMAT)** dataset from PhysioNet.

- Sampling frequency: 500 Hz
- EEG channels retained: 19
- Classification classes:
  - Class 0: Resting EEG
  - Class 1: Mental arithmetic EEG
- Epoch duration: 4 seconds
- Samples per epoch per channel: 2,000
- Clean epochs reported: 2,000

Dataset links:
- [PhysioNet EEGMAT Dataset](https://physionet.org/content/eegmat/1.0.0/)
- [Dataset DOI](https://doi.org/10.13026/C2JQ1P)

### Signal Preprocessing

The continuous EEG recordings undergo the following preprocessing steps:

1. Zero-phase FIR band-pass filtering from 0.5–45 Hz.
2. 50 Hz notch filtering to reduce power-line interference.
3. Segmentation into non-overlapping four-second epochs.
4. Identification of extreme-amplitude epochs using a peak-to-peak threshold above 228.93 µV.
5. Removal of flagged epochs, leaving 2,000 clean epochs.

### Dataset Splitting and Normalization

The technical evaluation report describes a participant-wise split:

- Training and validation: 27 participants, 1,580 epochs.
- Testing: 7 held-out participants, 420 epochs.

Channel-wise z-score normalization is calculated using training data only. Inverse-frequency class weights are used to address class imbalance.

**Evaluation note:** One section of the application documentation describes a window-level split, whereas the technical evaluation report describes a participant-wise split. The subject lists and evaluation code should be checked to confirm the split before the reported results are treated as independently verified.

## 5. Models and Implementation

### EEGNet

The primary deep learning model is EEGNet, implemented using TensorFlow/Keras.

Its architecture includes:

- Temporal convolution to learn temporal EEG features.
- Depthwise spatial convolution to learn spatial relationships between EEG channels.
- Separable convolution for further feature extraction.
- Dropout and MaxNorm constraints for regularization.

The model estimates the probability of mental arithmetic activity for each four-second EEG window.

### Traditional Machine Learning Models

Traditional machine learning approaches are also included for comparison:

- Support Vector Machine (SVM)
- Random Forest

These models provide additional classification approaches for evaluating EEG-based cognitive state recognition.

## 6. Streamlit Dashboard

The project includes an interactive Streamlit dashboard for demonstrating model predictions.

Features include:

- Replay of prepared and recorded EEG sessions.
- EEGNet-based prediction for individual EEG windows.
- Model-derived engagement score visualization.
- Smoothing across three consecutive windows (12 seconds).
- Classification into three display states:
  - Engaged: Score ≥ 0.60
  - Not engaged: Score ≤ 0.40
  - Uncertain: Score between 0.40 and 0.60

Task Pass/Fail outcomes are supplied separately and are used only to modify the advisory message. They are not predicted by EEGNet.

**Important:** The current application is a recorded-session replay demonstration. Live EEG acquisition and continuous real-time monitoring have not been implemented.

## 7. Hardware Integration

An optional ESP32-based visual indicator is designed to receive one-character serial commands from the dashboard.

Communication details:

- Communication: USB serial
- Baud rate: 115200
- Controller: ESP32 development board

| LED | GPIO Pin | Displayed State |
|---|---:|---|
| Green | 25 | Engaged |
| Blue | 26 | Uncertain |
| Red | 27 | Not engaged |

The character `O` turns all LEDs off when no task is running.

Hardware components described in the setup:

- ESP32 development board
- Green, blue and red LEDs
- Three 220 Ω resistors
- Breadboard
- Jumper wires
- USB cable

## 8. Reported Testing Results

The following metrics are reported for EEGNet evaluation on 420 test epochs from seven held-out participants, as described in the technical evaluation report.

| Metric | Reported Result |
|---|---:|
| Accuracy | 84.29% |
| Weighted Precision | 0.8386 |
| Weighted Recall | 0.8429 |
| Weighted F1-score | 0.8402 |
| Macro F1-score | 0.7832 |
| Resting Recall | 91.1% |
| Mental Arithmetic Recall | 63.8% |

### Confusion Matrix

| Actual Class | Predicted Resting | Predicted Arithmetic |
|---|---:|---:|
| Resting | 287 | 28 |
| Mental Arithmetic | 38 | 67 |

### Result Analysis

The reported results indicate that EEGNet performs better at identifying resting EEG epochs than mental arithmetic epochs.

- Resting recall is 91.1%.
- Mental arithmetic recall is 63.8%.
- The difference indicates that identifying mental arithmetic activity remains a challenge.
- The macro F1-score also reflects the effect of class imbalance on overall classification performance.

Additional SVM and Random Forest evaluation outputs are included in the repository's results folder where available.

## 9. Tools and Technologies

| Component | Technology |
|---|---|
| Dataset | EEGMAT – PhysioNet |
| Programming Language | Python |
| Deep Learning | TensorFlow / Keras |
| Primary Model | EEGNet |
| Machine Learning | SVM, Random Forest |
| Dashboard | Streamlit |
| Visualization | Plotly |
| Hardware | ESP32 |
| Communication | USB Serial |

## 10. Repository Structure

```text
NeuraX/
│
├── dataset/
│   └── dataset_info.md
│
├── docs/
│   ├── methodology.md
│   ├── results_analysis.md
│   ├── hardware_setup.md
│   └── references.md
│
├── live_prototype/
│
├── models/
│
├── preprocess/
│
├── results/
│
├── README.md
├── requirements.txt
└── .gitignore
```

The folders contain the project notebooks, trained models, preprocessing scripts, evaluation outputs and documentation.

## 11. Installation and Execution

### Prerequisites

- Python 3.10 or another version compatible with the project's TensorFlow dependencies.
- Git
- Required Python libraries listed in `requirements.txt`.

### Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd NeuraX
```

### Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Dashboard

Navigate to the directory containing the Streamlit application and run:

```bash
streamlit run app.py
```

Replace `app.py` with the actual dashboard script filename if it is different.

**Note:** The dashboard requires the corresponding project model and recorded-session files to be available in the expected locations.

## 12. Limitations and Future Scope

### Limitations

- The dataset contains recordings from healthy, awake participants rather than patients undergoing awake brain surgery.
- Mental arithmetic is a proxy for cognitive engagement and does not represent the full range of surgical tasks such as naming or counting.
- The held-out test set contains only seven participants.
- Mental arithmetic recall (63.8%) is lower than resting recall (91.1%).
- The dashboard replays recorded EEG windows; live EEG acquisition has not been implemented.
- Task Pass/Fail outcomes, drowsiness scenarios and sedation captions are simulated.
- The system has not been tested in an operating room.
- The prototype is not clinically validated.

### Future Scope

- Integration with a live EEG acquisition system.
- Evaluation using larger and more diverse participant datasets.
- Improvement of mental arithmetic classification performance.
- Further validation of participant-wise generalization.
- Exploration of additional cognitive tasks and EEG features.
- Further development and testing of hardware integration.

## 13. Team Members

| Name | Institution | Role |
|---|---|---|
| Aisiri P Hegde | MS Ramaiah Institute of Technology | Student |
| Mayra Bhatnagar | MS Ramaiah Institute of Technology | Student |
| Pranathi CK | MS Ramaiah Institute of Technology | Student |
| Tanushree B | MS Ramaiah Institute of Technology | Student |

## 14. Project Status

**Research and Demonstration Prototype**

NeuraX demonstrates an EEG-based cognitive state classification approach using deep learning, traditional machine learning and an interactive recorded-session dashboard.

It is intended strictly for academic research and demonstration purposes. It must not be used to guide patient care or surgical decisions.

## 15. References

1. EEG During Mental Arithmetic Tasks (EEGMAT), PhysioNet. https://physionet.org/content/eegmat/1.0.0/
2. EEGMAT Dataset DOI: https://doi.org/10.13026/C2JQ1P
3. Lawhern, V. J., et al. (2018). EEGNet: A Compact Convolutional Neural Network for EEG-based Brain-Computer Interfaces. *Journal of Neural Engineering*.
4. TensorFlow/Keras: https://www.tensorflow.org/
5. Streamlit: https://streamlit.io/
6. Plotly: https://plotly.com/
