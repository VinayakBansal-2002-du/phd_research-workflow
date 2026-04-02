import pandas as pd

# Load the messy data
df = pd.read_csv('data/sample_data.csv')

print("Missing values before cleaning:\n", df.isnull().sum())

# Fill missing numeric values with the average (mean) of that column
df['experiment_score'] = df['experiment_score'].fillna(df['experiment_score'].mean())
df['temperature'] = df['temperature'].fillna(df['temperature'].mean())
df['humidity'] = df['humidity'].fillna(df['humidity'].mean())

# Save the cleaned version
df.to_csv('data/cleaned_data.csv', index=False)
print("\nCleaned data saved to data/cleaned_data.csv")