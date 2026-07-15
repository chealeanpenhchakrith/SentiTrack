# SentiTrack

Predicting User Sentiment in Software Issue Reports

Machine Learning Project - ST2MLE

## Branch: feature/import-dataset (DEPRECATED)

### Dataset Issue

The `data/app_store_reviews_300k_35_columns.csv` dataset was found to be unsuitable for this project due to:

- **Template-generated reviews**: Most review texts are highly formulaic and repetitive (e.g., "Amazing experience. Exceeded my expectations." appears identically across many rows)
- **Extremely low vocabulary diversity**: After standard NLP preprocessing (lowercase, punctuation removal, lemmatization, stop-word removal), only **44 unique tokens** remain across 12,000 training documents
- **Trivial classification**: All models achieve 100% accuracy/F1-score, making meaningful comparison and analysis impossible

### Conclusion

This branch is archived. The project has moved back to `main` using a 20 Newsgroups (computing categories) + VADER sentiment labeling approach, which provides realistic results with meaningful model differentiation.
