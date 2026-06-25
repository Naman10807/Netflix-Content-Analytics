# Netflix Content Analytics

## Project Description

This project analyzes Netflix's content catalog to uncover patterns in titles, genres, countries, ratings, and release trends. Raw data is cleaned and transformed using Python and pandas to produce an analysis-ready dataset. Exploratory analysis covers content type distribution, geographic production, genre popularity, and audience segmentation by rating. Visualizations and summary insights support data-driven understanding of Netflix's global content strategy.

## Features

- **Data Cleaning Pipeline** — Load, inspect, and clean raw Netflix titles data; handle missing values, duplicates, and formatting issues
- **Content Type Analysis** — Compare Movies vs TV Shows with counts, percentages, and visual charts
- **Temporal Analysis** — Track yearly content additions and identify peak growth periods
- **Country Analysis** — Explore top producing countries and regional content distribution
- **Genre Analysis** — Identify most popular genres and their share of the catalog
- **Rating Analysis** — Examine rating distribution and classify content into Kids, Teens, and Adults segments
- **Data Visualizations** — Bar charts, line charts, and pie charts using matplotlib
- **Business Insights** — Actionable summaries derived from each analysis module

## Project Structure

```
Netflix/
├── data/
│   ├── raw/              # Unmodified source datasets
│   ├── staging/          # Intermediate cleaned data during ETL
│   └── processed/        # Analysis-ready datasets
├── notebooks/            # Python analysis scripts
├── sql/
│   ├── ddl/              # Table definitions and schema scripts
│   ├── queries/          # Analytical SQL queries
│   └── views/            # Reporting-layer SQL views
├── dashboard/
│   └── powerbi/          # Power BI reports and semantic models
├── images/               # Charts and visuals for reports
├── docs/                 # Project documentation
├── requirements.txt      # Python dependencies
└── README.md
```

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Power BI (Dashboard will be added later)
- Git

## Project Workflow

- Raw Dataset
- ↓
- Data Cleaning
- ↓
- Data Preprocessing
- ↓
- Exploratory Data Analysis
- ↓
- Business Insights
- ↓
- Clean Dataset Export
- ↓
- Power BI Dashboard (Coming Soon)

## Analysis Performed

- **Missing Value Analysis** — Identified and quantified missing values across all columns to assess data quality before cleaning.
- **Duplicate Detection** — Detected and removed duplicate rows to ensure each title appears only once in the dataset.
- **Date Conversion** — Converted the `date_added` column to datetime format for accurate temporal analysis.
- **Movie vs TV Show Analysis** — Compared the distribution of Movies and TV Shows using counts, percentages, and visual charts.
- **Year-wise Content Growth** — Analyzed titles added per year to identify peak growth periods and content expansion trends.
- **Country-wise Analysis** — Explored top producing countries and measured regional contribution to Netflix's global catalog.
- **Genre Analysis** — Examined genre frequency and popularity to understand content category preferences.
- **Business Insights** — Summarized key findings from each analysis module to support data-driven decision-making.

## Future Enhancements

- [ ] Interactive Power BI Dashboard
- [ ] Additional KPIs
- [ ] Dashboard Filters
- [ ] Trend Analysis
- [ ] Automated Data Refresh

## Author

Developed by:  
Naman Joshi

Purpose:  
Portfolio Project for Data Analytics and Placement Preparation.
