import pandas as pd

df = pd.read_csv(
    "data/cleaned_jobs.csv"
)

print(
    "Total Jobs:",
    len(df)
)

print(
    "\nTop Locations:"
)

print(
    df["Location"]
    .value_counts()
    .head(10)
)

print(
    "\nTop Companies:"
)

print(
    df["Company"]
    .value_counts()
    .head(10)
)

print(
    "\nTop Job Titles:"
)

print(
    df["Job Title"]
    .value_counts()
    .head(10)
)

import matplotlib.pyplot as plt

title_counts = (
    df["Job Title"]
    .value_counts()
    .head(10)
)

plt.figure(figsize=(10,5))

title_counts.plot(
    kind="bar"
)

plt.title(
    "Top 10 Job Titles"
)

plt.xlabel(
    "Job Titles"
)

plt.ylabel(
    "Count"
)

plt.tight_layout()

plt.savefig(
    "visualizations/top_job_titles.png"
)

plt.show()

company_counts = (
    df["Company"]
    .value_counts()
    .head(10)
)

plt.figure(figsize=(10,5))

company_counts.plot(
    kind="bar"
)

plt.title(
    "Top Companies"
)

plt.xlabel(
    "Company"
)

plt.ylabel(
    "Jobs"
)

plt.tight_layout()

plt.savefig(
    "visualizations/top_companies.png"
)

plt.show()


location_counts = (
    df["Location"]
    .value_counts()
    .head(10)
)

plt.figure(figsize=(10,5))

location_counts.plot(
    kind="bar"
)

plt.title(
    "Top Locations"
)

plt.xlabel(
    "Location"
)

plt.ylabel(
    "Jobs"
)

plt.tight_layout()

plt.savefig(
    "visualizations/top_locations.png"
)

plt.show()