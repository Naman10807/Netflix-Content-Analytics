# Import pandas for data manipulation and analysis
import pandas as pd

# Load the Netflix titles dataset from the raw data folder
df = pd.read_csv(r"data/raw/netflix_titles.csv")

# Display the first 5 rows of the dataset
print("First 5 rows:")
print(df.head())

# Display the last 5 rows of the dataset
print("Last 5 rows:")
print(df.tail())

# Count and display the number of rows
num_rows = len(df)
print("Number of rows:", num_rows)

# Count and display the number of columns
num_columns = len(df.columns)
print("Number of columns:", num_columns)

# Print the dataset shape (rows, columns)
print("Dataset shape:", df.shape)

# Display all column names in the dataset
print("Column names:")
print(df.columns)

# Display the total number of columns
total_columns = len(df.columns)
print("Total number of columns:", total_columns)

# Display column names
print("Column names:")
print(df.columns)

# Display the data type of each column
print("Data types:")
print(df.dtypes)

# Show summary statistics for numerical columns
print("Summary statistics for numerical columns:")
print(df.describe())

# Show summary statistics for categorical columns
print("Summary statistics for categorical columns:")
print(df.describe(include="object"))

# Count missing values in each column
missing_count = df.isnull().sum()

# Calculate missing value percentage for each column
missing_percent = (df.isnull().sum() / len(df)) * 100

# Combine counts and percentages into one table
missing_data = pd.DataFrame({
    "Missing Count": missing_count,
    "Missing Percentage": missing_percent
})

# Display results sorted by missing count in descending order
missing_data = missing_data.sort_values(by="Missing Count", ascending=False)
print("Missing values by column:")
print(missing_data)

# Count the number of duplicate rows in the dataset
duplicate_count = df.duplicated().sum()
print("Number of duplicate rows:", duplicate_count)

# Display duplicate rows if any exist
if duplicate_count > 0:
    print("Duplicate rows:")
    print(df[df.duplicated(keep=False)])
else:
    print("No duplicate rows found.")

# Remove duplicate rows from the dataset
df = df.drop_duplicates()

# Verify that all duplicate rows have been removed
remaining_duplicates = df.duplicated().sum()
print("Remaining duplicate rows:", remaining_duplicates)

if remaining_duplicates == 0:
    print("Verification passed: No duplicate rows remain.")
else:
    print("Verification failed: Duplicate rows still exist.")

# Convert date_added column to datetime format
# Convert date_added to datetime
df["date_added"] = pd.to_datetime(
    df["date_added"],
    errors="coerce"
)

print(df["date_added"].dtype)

# Save cleaned dataset
df.to_csv(
    r"data/processed/netflix_cleaned.csv",
    index=False
)

print("Cleaned dataset saved successfully!")

# Verify the conversion by checking the column data type
print("date_added data type:", df["date_added"].dtype)

# Display a sample of converted dates to confirm the format
print("Sample of converted date_added values:")
print(df["date_added"].head())

# Select all object (text) columns
object_columns = df.select_dtypes(include="object").columns

# Store a sample of values before removing spaces for comparison
before_cleaning = df[object_columns].head()

# Remove leading and trailing spaces from each object column
for col in object_columns:
    df[col] = df[col].str.strip()

# Display sample values after cleaning
after_cleaning = df[object_columns].head()
print("Before cleaning:")
print(before_cleaning)
print("After cleaning:")
print(after_cleaning)

# Verify that no leading or trailing spaces remain
print("Verification - spaces remaining in object columns:")
for col in object_columns:
    has_spaces = df[col].dropna().str.match(r"^\s|\s$", na=False).any()
    print(f"{col}: {has_spaces}")

# Export the cleaned dataframe to a CSV file
df.to_csv(
    r"E:\DA proj\Netflix\data\processed\netflix_cleaned.csv",
    index=False
)

print("Cleaned dataset saved successfully!")

# Display the dataset shape
print("Dataset shape:", df.shape)

# Display the number of rows
print("Number of rows:", len(df))

# Display the number of columns
print("Number of columns:", len(df.columns))
