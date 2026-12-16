Members:
Aisiri P Hegde -- MS Ramaiah Institute of Technology -- Student
Mayra Bhatnagar -- MS Ramaiah Institute of Technology -- Student
Pranathi CK -- MS Ramaiah Institute of Technology -- Student
Tanushree B -- MS Ramaiah Institute of Technology -- Student

Approach
The NeuraX project uses the EEG During Mental Arithmetic Tasks (EEGMAT)
dataset from PhysioNet to distinguish baseline resting EEG (class 0)
from active mental arithmetic EEG (class 1). The recordings are sampled
at 500 Hz, and 19 scalp EEG channels are retained. Continuous signals
are preprocessed using a zero-phase FIR band-pass filter from 0.5--45 Hz
and a 50 Hz notch filter, then segmented into non-overlapping
four-second epochs containing 2,000 samples per channel. Fourteen
extreme-amplitude epochs were flagged using a peak-to-peak threshold
above 228.93 µV, leaving 2,000 clean epochs.
A compact EEGNet model implemented with TensorFlow/Keras is trained on
the preprocessed epochs. The model uses temporal convolution, depthwise
spatial convolution and separable convolution to learn EEG features,
with dropout and MaxNorm constraints for regularization. Channel-wise
z-score normalization is calculated using training data only, and
inverse-frequency class weights are used to address the class imbalance.
The technical evaluation report describes a participant-wise split with
27 participants (1,580 epochs) for training/validation and seven
held-out participants (420 epochs) for testing.
The trained model estimates the probability of the mental-arithmetic
class for each four-second EEG window. The Streamlit dashboard replays
prepared EEG sessions, displays the model-derived engagement score, and
smooths the score across three consecutive windows (12 seconds). The
documented thresholds classify scores of 0.60 or above as Engaged, 0.40
or below as Not engaged, and intermediate values as Uncertain. Task
Pass/Fail outcomes are supplied separately and are used only to modify
the advisory message; they are not predicted by EEGNet.
An optional ESP32 hardware indicator receives a one-character serial
command from the dashboard at 115200 baud and displays the state using
three LEDs: green for Engaged (GPIO 25), blue for Uncertain (GPIO 26),
and red for Not engaged (GPIO 27). The character `O` turns all LEDs off
when no task is running. The current application is a recorded-session
replay demonstration, not a live EEG acquisition system.

Reported Testing Accuracy
Overall accuracy: 84.29% (354 correct predictions out of 420 test epochs)
Weighted precision: 0.8386
Weighted recall: 0.8429
Weighted F1-score: 0.8402
Macro F1-score: 0.7832
Resting recall: 91.1% (287/315)
Mental arithmetic recall: 63.8% (67/105)
Method: Evaluation on 420 epochs from seven held-out participants,
as described in the technical evaluation report.

The reported confusion matrix is:
Actual class          Predicted Resting   Predicted Arithmetic
---
Resting                             287                     28
Mental Arithmetic                    38                     67

The model performs better at identifying resting epochs than
mental-arithmetic epochs. The report also notes that the application
documentation describes a window-level split in one section, whereas the
technical evaluation report describes a participant-wise split. The
subject lists and evaluation code should be checked to confirm the split
before the reported results are treated as independently verified.

Tools Used
Dataset: EEGMAT --- PhysioNet
Programming language: Python
Deep learning framework: TensorFlow / Keras
Model: EEGNet
Dashboard: Streamlit
Visualization: Plotly
Hardware: ESP32 development board, green/blue/red LEDs, three
220 Ω resistors, breadboard, jumper wires and USB cable
Communication: USB serial communication at 115200 baud
Limitations
The dataset contains recordings from healthy, awake participants,
not patients undergoing awake brain surgery.
Mental arithmetic is a proxy for cognitive engagement and does not
represent the full range of surgical tasks such as naming or
counting.
The held-out test set contains only seven participants.
Arithmetic recall (63.8%) is lower than resting recall (91.1%).
The dashboard replays recorded EEG windows; live EEG acquisition and
continuous real-time monitoring have not been implemented.
Task Pass/Fail outcomes, drowsiness scenarios and sedation captions
are simulated.
The system has not been tested in an operating room and is not a
clinically validated medical device.
Project status: Research and demonstration prototype only. It must
not be used to guide patient care or surgical decisions.
