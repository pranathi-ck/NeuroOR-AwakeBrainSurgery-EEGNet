# Results and Performance Analysis

## 1. Overview

NeuraX explores the classification of resting-state EEG and mental arithmetic EEG using three approaches:

- EEGNet
- Support Vector Machine (SVM)
- Random Forest

The models are developed to investigate the classification of two EEG conditions:

- Class 0: Resting
- Class 1: Mental Arithmetic

## 2. EEGNet Evaluation

The EEGNet model is evaluated on 420 held-out epochs from seven participants, as described in the technical evaluation report.

### Reported Performance Metrics

| Evaluation Metric | Result |
|---|---:|
| Overall Accuracy | 84.29% |
| Weighted Precision | 83.86% |
| Weighted Recall | 84.29% |
| Weighted F1-score | 84.02% |
| Macro F1-score | 78.32% |

### Class-wise Recall

| Class | Correct Predictions | Recall |
|---|---:|---:|
| Resting | 287/315 | 91.1% |
| Mental Arithmetic | 67/105 | 63.8% |

The model demonstrates better recognition of resting EEG than mental arithmetic EEG.

The difference in class-wise recall indicates that mental arithmetic classification requires further investigation and improvement.

## 3. EEGNet Confusion Matrix

The reported confusion matrix is:

| Actual Class | Predicted Resting | Predicted Arithmetic |
|---|---:|---:|
| Resting | 287 | 28 |
| Mental Arithmetic | 38 | 67 |

The results indicate:

- 287 resting epochs are correctly classified.
- 28 resting epochs are incorrectly classified as mental arithmetic.
- 67 mental arithmetic epochs are correctly classified.
- 38 mental arithmetic epochs are incorrectly classified as resting.

## 4. Support Vector Machine Evaluation

An SVM-based classifier is also implemented and evaluated.

The repository includes:

- SVM held-out confusion matrix.
- SVM held-out evaluation metrics.
- SVM per-subject held-out results.

The corresponding files are available in the `results/` directory.

Refer to the uploaded CSV files for the numerical evaluation results.

## 5. Random Forest Evaluation

A Random Forest classifier is explored as an additional machine learning approach.

Its implementation is available in the `models/` directory.

The repository also includes a Random Forest confusion matrix for visual inspection of its classification performance.

Further numerical evaluation and comparison can be added as the experiments are verified.

## 6. Model Comparison

EEGNet and SVM are compared as part of the project evaluation.

The repository includes a visual comparison of their reported results.

The comparison is intended to examine the performance of a deep learning approach against a conventional machine learning classifier.

A complete quantitative comparison should use the same held-out participants, test epochs and evaluation metrics for all models.

## 7. Key Observations

1. EEGNet achieves a reported overall test accuracy of 84.29%.
2. Resting EEG is identified more accurately than mental arithmetic EEG.
3. Mental arithmetic recall is comparatively lower at 63.8%.
4. The class imbalance in the test set should be considered when interpreting overall accuracy.
5. Further investigation is required to improve generalization across participants.

## 8. Limitations of the Evaluation

- The EEGNet test set contains seven held-out participants.
- Mental arithmetic recall is lower than resting recall.
- Participant-wise separation should be verified against the actual split files and evaluation code.
- Model comparisons should use identical evaluation conditions.
- The reported performance reflects classification of recorded EEG epochs and does not establish clinical effectiveness.

## 9. Future Improvements

Potential future work includes:

- Improving mental arithmetic classification.
- Investigating class imbalance and misclassified epochs.
- Evaluating model generalization across participants.
- Adding ROC and precision-recall analysis.
- Investigating EEG frequency-band contributions.
- Exploring probability calibration.
- Extending the prototype towards live EEG acquisition.

## 10. Conclusion

The experiments demonstrate the feasibility of using EEG-based machine learning and deep learning approaches to distinguish resting-state and mental arithmetic EEG.

The reported EEGNet results provide a starting point for further investigation, while the SVM and Random Forest implementations offer additional approaches for comparative analysis.

NeuraX remains an experimental research and demonstration prototype.
