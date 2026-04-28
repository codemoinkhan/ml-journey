# 🤖 ML Journey — From Zero to Job Ready

Learning Machine Learning from scratch.  
By **Moin Khan** | Started April 2026

## Progress

| Topic | Status |
|-------|--------|
| NumPy | ✅ Done |
| Pandas | ✅ Done |
| Linear Regression — House Price Predictor | ✅ Done |
| Decision Tree — Titanic Survival Predictor | ✅ Done |
| Random Forest — Titanic Survival Predictor | ✅ Done |
| Real ML Project | 🔥 Next |

## Projects Built

### 🏠 House Price Predictor
- Algorithm: Linear Regression
- Predicted house prices based on size
- Learned: features vs target, train/test split, MAE
- Result: Perfect predictions on clean linear data

### 🚢 Titanic Survival Predictor — Decision Tree
- Algorithm: Decision Tree
- Predicted survival of Titanic passengers
- Learned: classification, encoding, overfitting, max_depth
- Accuracy: **80.45%**

### 🌲 Titanic Survival Predictor — Random Forest
- Algorithm: Random Forest (100 trees, max_depth=7)
- Improved on Decision Tree using ensemble learning
- Learned: ensemble learning, n_estimators, bias-variance tradeoff
- Accuracy: **82.68%**
- Jack: Did not survive ❌ | Rose: Survived ✅

## Key Concepts Learned

| Concept | Description |
|---------|-------------|
| Regression vs Classification | Regression predicts numbers, Classification predicts categories |
| Train/Test Split | 80% training, 20% testing — always test on unseen data |
| Overfitting | Model memorizes training data, fails on new data |
| Underfitting | Model too simple, misses patterns |
| Bias-Variance Tradeoff | Sweet spot between underfitting and overfitting |
| Feature Encoding | Converting text to numbers for ML models |
| MAE | Mean Absolute Error — measures regression accuracy |
| Accuracy Score | % of correct predictions — measures classification accuracy |
| max_depth | Controls tree depth to prevent overfitting |
| n_estimators | Number of trees in Random Forest |

## Model Comparison

| Model | Training Accuracy | Testing Accuracy | Gap |
|-------|------------------|-----------------|-----|
| Decision Tree (max_depth=5) | 85.67% | 80.45% | 5.22% |
| Random Forest (max_depth=7) | 90.17% | 82.68% | 7.49% |

## Tech Stack
- Python 3.14
- NumPy 2.4
- Pandas 3.0
- Scikit-learn 1.8
- Seaborn (dataset loading)