import pandas as pd

df = pd.read_csv(
    "data/raw_jobs.csv"
)

print(
    "Before Cleaning:",
    df.shape
)

print(
    "\nDuplicates:"
)

print(
    df.duplicated().sum()
)

df.drop_duplicates(
    inplace=True
)

print(
    "\nAfter Cleaning:"
)

print(
    df.shape
)

df.to_csv(
    "data/cleaned_jobs.csv",
    index=False
)

print(
    "\nClean Dataset Saved"
)