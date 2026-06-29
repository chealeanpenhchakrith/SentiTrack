# SentiTrack

Predicting User Sentiment in Software Issue Reports

Machine Learning Project - ST2MLE

## Files

- `SentiTrack_Final.ipynb` — Complete Jupyter Notebook with all code, analysis, and visualizations
- `build_notebook.py` — Script to regenerate the notebook
- `collect_data.py` — GitHub Issues data collection script (alternative data source)

## Pipeline Overview

1. **Data Loading** — 20 Newsgroups computing categories + VADER sentiment labeling
2. **EDA** — Class distribution, text length analysis, VADER score distribution
3. **Preprocessing** — Lowercase, punctuation removal, lemmatization, stop-word removal
4. **Vectorization** — BoW, TF-IDF, Word2Vec, BERT embeddings
5. **Class Imbalance** — SMOTE oversampling
6. **Models** — Naive Bayes, Decision Trees (pre/post pruning), Random Forest, AdaBoost
7. **Tuning** — GridSearchCV (5-fold), PCA
8. **Evaluation** — Accuracy, Precision, Recall, F1-score, Confusion Matrix
9. **Comparison** — Visual bar charts and discussion

## How to Run

Open `SentiTrack_Final.ipynb` in Jupyter and run all cells.

Required packages: scikit-learn, nltk, imbalanced-learn, pandas, numpy, matplotlib, seaborn
Optional: gensim (Word2Vec), transformers+torch (BERT)
