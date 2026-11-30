# Predictive Analysis

A desktop machine-learning demo for exploring heart disease data. Enter a patient's measurements to compare predictions from four classification models, inspect model visualizations, and view feature correlations.

## Machine-learning workflow

The app loads the bundled `heart.csv`. Its 13 clinical features are used as model inputs, and `target` is the class label. Duplicate and incomplete rows are removed by the models that preprocess the dataset.

When you select **Predict**, the app trains each model on the dataset and displays:

- The model's estimated probability for target class `0`, shown as **Risk (%)**.
- An accuracy score estimated using the model's configured evaluation method.

The models use different approaches:

| Model | Approach | Evaluation in the code |
|---|---|---|
| Decision Tree | A shallow tree (`max_depth=3`) learns feature-based decision rules. | 80/20 train-test split |
| Logistic Regression | A linear classifier trained on standardized features. | 5-fold cross-validation |
| K-Nearest Neighbors | Classifies from nearby examples using standardized features (`k=7`). | 10-fold cross-validation |
| Random Forest | Combines 100 decision trees and standardizes the features. | 13-fold cross-validation |

The app can also display decision-tree feature importance, logistic-regression feature weights, random-forest feature importance, and a correlation heatmap.

**Interpretation:** In this dataset, `target = 0` means heart disease and `target = 1` means no heart disease. All four models display the probability of class `0` as **Risk (%)**, so this value represents the model's estimated probability of heart disease. Accuracy values are estimates from different evaluation methods, so compare them as a guide rather than a strict ranking. This project is for learning and is not a medical diagnostic tool.

## Run

Install the required packages:

```bash
python -m pip install customtkinter pandas pillow seaborn matplotlib scikit-learn
```

From the project directory, run:

```bash
python start_page.py
```

Python's Tkinter must also be available in your installation.
