import pandas as pd 

df = pd.read_csv("./data/app_store_reviews_300k_35_columns.csv")
print(df[["app_name", "category", "review_text", "sentiment_label"]].head(20))



