# Import pandas for data analysis
import pandas as pd

# Load the cleaned Netflix dataset
df = pd.read_csv(
    r"E:\DA proj\Netflix\data\processed\netflix_cleaned.csv"
)

# Display the first 10 values from the country column
print("First 10 values in the country column:")
print(df["country"].head(10))

# Count missing values in the country column
missing_country = df["country"].isnull().sum()
print("Missing values in country column:", missing_country)

# Remove rows with missing country values
country_data = df.dropna(subset=["country"]).copy()

# Split rows that contain multiple countries
country_data["country"] = country_data["country"].str.split(",")

# Create one row per country
country_data = country_data.explode("country")

# Remove leading and trailing spaces from country names
country_data["country"] = country_data["country"].str.strip()

# Create cleaned country dataset
country_cleaned = country_data.copy()

# Display the first 10 rows of the cleaned country dataset
print("First 10 rows of cleaned country dataset:")
print(country_cleaned.head(10))

# Count titles produced by each country
country_counts = country_cleaned["country"].value_counts()

# Sort countries by title count in descending order and get top 15
top_15_countries = country_counts.head(15)

# Display the top 15 countries
print("Top 15 countries by number of titles:")
print(top_15_countries)

# Find the country with the highest number of titles
top_country = country_counts.idxmax()

# Get the title count for that country
top_country_count = country_counts.max()

# Print the country name and title count
print("Country with most titles:", top_country)
print("Number of titles:", top_country_count)

# Get top 10 countries by title count
top_10_countries = country_counts.head(10)

# Calculate total titles in the cleaned country dataset
total_country_titles = len(country_cleaned)

# Calculate percentage contribution of each top 10 country
top_10_percent = (top_10_countries / total_country_titles * 100).round(2)

# Print the results
print("Percentage contribution of top 10 countries:")
print(top_10_percent)

# Import matplotlib for creating charts
import matplotlib.pyplot as plt

# Sort top 10 countries for horizontal bar chart display
top_10_sorted = top_10_countries.sort_values(ascending=True)

# Create a horizontal bar chart
plt.barh(top_10_sorted.index, top_10_sorted.values)

# Add chart title and axis labels
plt.title("Top 10 Countries by Number of Titles")
plt.xlabel("Number of Titles")
plt.ylabel("Country")

# Display values beside each bar
for i, count in enumerate(top_10_sorted.values):
    plt.text(count, i, f" {int(count)}", va="center", ha="left")

# Show the chart
plt.show()

# Calculate additional metrics for business insights
unique_countries = len(country_counts)
top_10_combined_percent = round(top_10_percent.sum(), 2)
second_country = top_10_countries.index[1]
second_country_count = int(top_10_countries.iloc[1])
top_country_share = top_10_percent.iloc[0]

# Print 5 business insights based on country analysis
print("\nBusiness Insights - Country Analysis:\n")

print(
    "1.",
    top_country,
    "leads Netflix content production with",
    int(top_country_count),
    "titles, making it the dominant source market in the catalog.",
)

print(
    "\n2. The top 10 countries account for",
    top_10_combined_percent,
    "% of all country-tagged titles, showing that content is highly concentrated in a few key markets.",
)

print(
    "\n3.",
    second_country,
    "ranks second with",
    second_country_count,
    "titles, highlighting strong growth in non-US content production.",
)

print(
    "\n4. There are",
    int(missing_country),
    "titles with missing country data, which may limit the accuracy of regional content analysis.",
)

print(
    "\n5. Netflix sources content from",
    unique_countries,
    "unique countries, reflecting a globally diverse catalog despite concentration among the top producers.",
)
