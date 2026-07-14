from src.preprocess import load_data
from src.business import get_summary

df = load_data("data/15_jun_logs.csv")

summary = get_summary(df)

print(summary)
