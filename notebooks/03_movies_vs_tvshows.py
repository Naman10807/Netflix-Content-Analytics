# Import pandas for data analysis
import pandas as pd

# Load the cleaned Netflix dataset
df = pd.read_csv(
    r"E:\DA proj\Netflix\data\processed\netflix_cleaned.csv"
)

# Count total Movies
movie_count = (df["type"] == "Movie").sum()

# Count total TV Shows
tv_show_count = (df["type"] == "TV Show").sum()

# Print both counts clearly
print("Total Movies:", movie_count)
print("Total TV Shows:", tv_show_count)

# Calculate total number of titles
total_titles = len(df)

# Calculate percentage of Movies
movie_percent = round((movie_count / total_titles) * 100, 2)

# Calculate percentage of TV Shows
tv_show_percent = round((tv_show_count / total_titles) * 100, 2)

# Print the percentages clearly
print("Percentage of Movies:", movie_percent, "%")
print("Percentage of TV Shows:", tv_show_percent, "%")

# Import matplotlib for creating charts
import matplotlib.pyplot as plt

# Prepare labels and counts for the bar chart
labels = ["Movies", "TV Shows"]
counts = [movie_count, tv_show_count]

# Create a bar chart
plt.bar(labels, counts)

# Add chart title and axis labels
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Content Type")
plt.ylabel("Count")

# Display count values above each bar
for i, count in enumerate(counts):
    plt.text(i, count, str(count), ha="center", va="bottom")

# Show the chart
plt.show()

# Prepare labels and values for the pie chart
pie_labels = ["Movies", "TV Shows"]
pie_values = [movie_count, tv_show_count]

# Create a pie chart with percentage labels on each slice
plt.pie(pie_values, labels=pie_labels, autopct="%1.2f%%")

# Add chart title
plt.title("Distribution of Movies and TV Shows on Netflix")

# Show the pie chart
plt.show()

# Load date_added column and convert to datetime format
df["date_added"] = pd.to_datetime(df["date_added"])

# Extract the year from date_added into a new column
df["added_year"] = df["date_added"].dt.year

# Display the first 5 values of date_added
print("First 5 values of date_added:")
print(df["date_added"].head())

# Display the first 5 values of added_year
print("First 5 values of added_year:")
print(df["added_year"].head())

# Count total titles added each year
titles_per_year = df["added_year"].value_counts().sort_index()

# Print the result sorted by year in ascending order
print("Total titles added each year:")
print(titles_per_year)

# Find the year with the highest number of titles added
peak_year = titles_per_year.idxmax()

# Find the number of titles added in that year
peak_count = titles_per_year.max()

# Print the result clearly
print("Year with most titles added:", peak_year)
print("Number of titles added:", peak_count)

# Find the year with the lowest number of titles added
lowest_year = titles_per_year.idxmin()

# Find the number of titles added in that year
lowest_count = titles_per_year.min()

# Print the result clearly
print("Year with fewest titles added:", lowest_year)
print("Number of titles added:", lowest_count)

# Prepare years and counts for the line chart
years = titles_per_year.index
yearly_counts = titles_per_year.values

# Create a line chart with markers on data points
plt.plot(years, yearly_counts, marker="o")

# Add chart title and axis labels
plt.title("Netflix Titles Added Per Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles Added")

# Add grid to the chart
plt.grid(True)

# Show the line chart
plt.show()

# Create a bar chart for yearly content additions
plt.bar(years, yearly_counts)

# Add chart title and axis labels
plt.title("Yearly Content Additions on Netflix")
plt.xlabel("Year")
plt.ylabel("Number of Titles Added")

# Display values on top of each bar
for i, count in enumerate(yearly_counts):
    plt.text(years[i], count, str(count), ha="center", va="bottom")

# Show the bar chart
plt.show()

# Calculate additional metrics for business insights
average_titles_per_year = round(titles_per_year.mean(), 2)
first_year = int(titles_per_year.index[0])
last_year = int(titles_per_year.index[-1])
first_year_count = int(titles_per_year.iloc[0])
last_year_count = int(titles_per_year.iloc[-1])

# Print 5 business insights based on yearly content growth analysis
print("\nBusiness Insights - Yearly Content Growth Analysis:\n")

print(
    "1. Netflix content additions grew from",
    first_year_count,
    "titles in",
    first_year,
    "to",
    last_year_count,
    "titles in",
    last_year,
    ", showing strong long-term catalog expansion.",
)

print(
    "\n2. The peak year for content additions was",
    int(peak_year),
    "with",
    int(peak_count),
    "titles added, representing the highest annual catalog growth in the dataset.",
)

print(
    "\n3. The slowest growth year was",
    int(lowest_year),
    "with only",
    int(lowest_count),
    "title(s) added, reflecting Netflix's early-stage content library phase.",
)

print(
    "\n4. On average, Netflix added approximately",
    average_titles_per_year,
    "titles per year, indicating sustained investment in content over time.",
)

print(
    "\n5. After peaking in",
    int(peak_year),
    ", annual additions declined to",
    last_year_count,
    "titles in",
    last_year,
    ", suggesting a shift from rapid expansion to more controlled growth.",
)
