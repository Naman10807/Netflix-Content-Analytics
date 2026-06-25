# Import pandas for data analysis
import pandas as pd

# Load the cleaned Netflix dataset
df = pd.read_csv(r"data/processed/netflix_cleaned.csv")

# Display the first 10 values from the listed_in column
print("First 10 values in the listed_in column:")
print(df["listed_in"].head(10))

# Count missing values in the listed_in column
missing_listed_in = df["listed_in"].isnull().sum()
print("Missing values in listed_in column:", missing_listed_in)

# Remove rows with missing listed_in values
genre_data = df.dropna(subset=["listed_in"]).copy()

# Split rows that contain multiple genres
genre_data["listed_in"] = genre_data["listed_in"].str.split(",")

# Create one row per genre
genre_data = genre_data.explode("listed_in")

# Remove leading and trailing spaces from genre names
genre_data["listed_in"] = genre_data["listed_in"].str.strip()

# Create cleaned genre dataset
genre_cleaned = genre_data.copy()

# Display the first 10 genres
print("First 10 genres:")
print(genre_cleaned["listed_in"].head(10))

# Count the frequency of each genre
genre_counts = genre_cleaned["listed_in"].value_counts()

# Sort in descending order and display the top 15 genres
top_15_genres = genre_counts.head(15)

print("Top 15 genres by frequency:")
print(top_15_genres)

# Find the most common genre
top_genre = genre_counts.idxmax()

# Get the frequency of the most common genre
top_genre_count = genre_counts.max()

# Print the genre name and frequency
print("Most common genre:", top_genre)
print("Frequency:", top_genre_count)

# Get top 10 genres by frequency
top_10_genres = genre_counts.head(10)

# Calculate total genre entries in the cleaned genre dataset
total_genre_entries = len(genre_cleaned)

# Calculate percentage contribution of each top 10 genre
top_10_genre_percent = (top_10_genres / total_genre_entries * 100).round(2)

# Print the results
print("Percentage contribution of top 10 genres:")
print(top_10_genre_percent)

# Import matplotlib for creating charts
import matplotlib.pyplot as plt

# Sort top 10 genres for horizontal bar chart display
top_10_sorted = top_10_genres.sort_values(ascending=True)

# Create a horizontal bar chart
plt.barh(top_10_sorted.index, top_10_sorted.values)

# Add chart title and axis labels
plt.title("Top 10 Genres by Frequency")
plt.xlabel("Frequency")
plt.ylabel("Genre")

# Display values beside each bar
for i, count in enumerate(top_10_sorted.values):
    plt.text(count, i, f" {int(count)}", va="center", ha="left")

# Show the chart
plt.show()

# Prepare labels and values for the pie chart
pie_labels = top_10_genres.index
pie_values = top_10_genres.values

# Create a pie chart with percentage labels on each slice
plt.pie(pie_values, labels=pie_labels, autopct="%1.2f%%")

# Add chart title
plt.title("Top 10 Genres Distribution")

# Show the pie chart
plt.show()

# Calculate additional metrics for business insights
unique_genres = len(genre_counts)
top_10_combined_percent = round(top_10_genre_percent.sum(), 2)
second_genre = top_10_genres.index[1]
second_genre_count = int(top_10_genres.iloc[1])

# Print 5 business insights based on genre analysis
print("\nBusiness Insights - Genre Analysis:\n")

print(
    "1.",
    top_genre,
    "is the most common genre with",
    int(top_genre_count),
    "titles, indicating strong demand for globally sourced film content on the platform.",
)

print(
    "\n2. The top 10 genres account for",
    top_10_combined_percent,
    "% of all genre tags, showing that viewer offerings are concentrated in a few popular categories.",
)

print(
    "\n3.",
    second_genre,
    "ranks second with",
    second_genre_count,
    "titles, highlighting drama as a core content pillar alongside international movies.",
)

print(
    "\n4. Netflix titles are tagged across",
    unique_genres,
    "unique genres, reflecting a diverse catalog that spans multiple audience interests.",
)

print(
    "\n5. With",
    int(missing_listed_in),
    "missing genre entries, content categorization is largely complete, supporting reliable genre-based recommendations and analysis.",
)
