# Import pandas for data analysis
import pandas as pd

# Import matplotlib for creating charts
import matplotlib.pyplot as plt

# Load the cleaned Netflix dataset
df = pd.read_csv("../data/processed/netflix_cleaned.csv")

# Count total Movies
movie_count = (df["type"] == "Movie").sum()

# Count total TV Shows
tv_show_count = (df["type"] == "TV Show").sum()

# Print the counts clearly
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

# Prepare labels and counts for the bar chart
labels = ["Movies", "TV Shows"]
counts = [movie_count, tv_show_count]

# Create a bar chart
plt.bar(labels, counts)

# Add chart title and axis labels
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Content Type")
plt.ylabel("Count")

# Display count values on top of each bar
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
