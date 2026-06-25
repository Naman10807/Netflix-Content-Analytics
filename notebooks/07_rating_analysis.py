# Import pandas for data analysis
import pandas as pd

# Load the cleaned Netflix dataset
df = pd.read_csv(r"data/processed/netflix_cleaned.csv")

# Display all unique values from the rating column
print("Unique values in the rating column:")
print(df["rating"].unique())

# Count missing values in the rating column
missing_rating = df["rating"].isnull().sum()
print("Missing values in rating column:", missing_rating)

# Count the frequency of each rating
rating_counts = df["rating"].value_counts()

# Display all rating counts sorted in descending order
print("Frequency of each rating:")
print(rating_counts)

# Find the most common rating
top_rating = rating_counts.idxmax()

# Get the frequency of the most common rating
top_rating_count = rating_counts.max()

# Print the rating and its frequency
print("Most common rating:", top_rating)
print("Frequency:", top_rating_count)

# Calculate total number of titles
total_titles = len(df)

# Calculate percentage contribution of each rating
rating_percent = (rating_counts / total_titles * 100).round(2)

# Print the results
print("Percentage contribution of each rating:")
print(rating_percent)

# Import matplotlib for creating charts
import matplotlib.pyplot as plt

# Create a bar chart for rating distribution
plt.bar(rating_counts.index, rating_counts.values)

# Add chart title and axis labels
plt.title("Rating Distribution on Netflix")
plt.xlabel("Rating")
plt.ylabel("Count")

# Display values above each bar
for i, count in enumerate(rating_counts.values):
    plt.text(i, count, str(count), ha="center", va="bottom")

# Show the chart
plt.show()

# Prepare labels and values for the pie chart
pie_labels = rating_counts.index
pie_values = rating_counts.values

# Create a pie chart with percentage labels on each slice
plt.pie(pie_values, labels=pie_labels, autopct="%1.2f%%")

# Add chart title
plt.title("Rating Distribution on Netflix")

# Show the pie chart
plt.show()

# Define rating groups for Kids, Teens, and Adults
kids_ratings = ["G", "TV-Y", "TV-Y7", "TV-Y7-FV", "TV-G"]
teens_ratings = ["PG", "TV-PG", "PG-13", "TV-14"]
adults_ratings = ["TV-MA", "R", "NC-17", "NR", "UR"]

# Classify each title into an audience segment
def classify_rating(rating):
    if rating in kids_ratings:
        return "Kids"
    elif rating in teens_ratings:
        return "Teens"
    elif rating in adults_ratings:
        return "Adults"
    else:
        return "Adults"

df["audience_segment"] = df["rating"].apply(classify_rating)

# Calculate the number of titles in each segment
kids_count = (df["audience_segment"] == "Kids").sum()
teens_count = (df["audience_segment"] == "Teens").sum()
adults_count = (df["audience_segment"] == "Adults").sum()

# Print the results clearly
print("Audience segment counts:")
print("Kids:", kids_count)
print("Teens:", teens_count)
print("Adults:", adults_count)

# Calculate additional metrics for business insights
kids_percent = round((kids_count / total_titles) * 100, 2)
teens_percent = round((teens_count / total_titles) * 100, 2)
adults_percent = round((adults_count / total_titles) * 100, 2)
top_rating_share = rating_percent.iloc[0]

# Print 5 business insights based on rating and audience segmentation
print("\nBusiness Insights - Rating and Audience Analysis:\n")

print(
    "1.",
    top_rating,
    "is the most common rating with",
    int(top_rating_count),
    "titles, making mature TV content the largest single rating category on the platform.",
)

print(
    "\n2. Adult-oriented content accounts for",
    adults_percent,
    "% of titles (",
    int(adults_count),
    "titles), showing that Netflix's catalog is heavily weighted toward mature audiences.",
)

print(
    "\n3. Teen-focused content represents",
    teens_percent,
    "% of the library (",
    int(teens_count),
    "titles), forming a strong secondary segment for family and young adult viewers.",
)

print(
    "\n4. Kids content makes up only",
    kids_percent,
    "% of titles (",
    int(kids_count),
    "titles), indicating a relatively smaller but dedicated children's offering.",
)

print(
    "\n5. With",
    int(missing_rating),
    "missing ratings and clear audience segmentation, Netflix can use rating data to guide parental controls, content recommendations, and regional compliance strategies.",
)
