# Netflix Content Analytics — Key Findings

This document summarizes the main results from the Netflix Content Analytics project, based on analysis of the cleaned dataset (`netflix_cleaned.csv`).

---

## 1. Dataset Overview

| Metric | Value |
|--------|-------|
| Total titles | 8,807 |
| Total columns | 12 |
| Duplicate rows | 0 |

The dataset includes 12 attributes: `show_id`, `type`, `title`, `director`, `cast`, `country`, `date_added`, `release_year`, `rating`, `duration`, `listed_in`, and `description`.

**Data quality highlights:**

- **Director** has the highest missing rate (2,634 null values), followed by **country** (831) and **cast** (825).
- **Rating** and **duration** are nearly complete, with only 4 and 3 missing values respectively.
- After cleaning, duplicate rows were removed and the `date_added` column was converted to datetime format for temporal analysis.

---

## 2. Movie vs TV Show Analysis

| Content Type | Count | Share |
|--------------|-------|-------|
| Movies | 6,131 | 69.62% |
| TV Shows | 2,676 | 30.38% |

**Key finding:** Movies dominate the Netflix catalog, accounting for roughly **7 in 10 titles**. TV Shows represent a meaningful but smaller share at just over **30%**, indicating a film-first content strategy in this dataset.

---

## 3. Content Growth Analysis

| Metric | Value |
|--------|-------|
| Peak year | 2019 (1,999 titles added) |
| Lowest year | 2010 (1 title added) |
| First recorded year | 2008 (2 titles) |
| Most recent year | 2021 (1,498 titles) |
| Average titles per year | 622 |

**Key findings:**

- Content additions grew sharply from **2016 onward**, reflecting aggressive catalog expansion.
- **2019** was the peak year for new titles, with nearly **2,000 additions**.
- Additions declined after 2019 (1,878 in 2020; 1,498 in 2021), suggesting a shift from rapid expansion toward more controlled growth.

---

## 4. Country Analysis

| Metric | Value |
|--------|-------|
| Unique countries | 123 |
| Titles with missing country | 831 |
| Top country | United States (3,690 titles) |

**Top 5 producing countries:**

| Rank | Country | Titles |
|------|---------|--------|
| 1 | United States | 3,690 |
| 2 | India | 1,046 |
| 3 | United Kingdom | 806 |
| 4 | Canada | 445 |
| 5 | France | 393 |

**Key findings:**

- The **United States** is the dominant content source, producing more titles than the next four countries combined.
- The **top 10 countries** account for **75.42%** of all country-tagged titles, showing high geographic concentration.
- Despite this concentration, content is sourced from **123 unique countries**, reflecting global catalog diversity.

---

## 5. Genre Analysis

| Metric | Value |
|--------|-------|
| Unique genres | 42 |
| Most common genre | International Movies (2,752) |
| Top 10 genres share | 65.77% of all genre tags |

**Top 5 genres:**

| Rank | Genre | Frequency |
|------|-------|-----------|
| 1 | International Movies | 2,752 |
| 2 | Dramas | 2,427 |
| 3 | Comedies | 1,674 |
| 4 | International TV Shows | 1,351 |
| 5 | Documentaries | 869 |

**Key findings:**

- **International Movies** and **Dramas** are the two largest genre categories, highlighting demand for global film content and narrative storytelling.
- Genre tags are complete with **zero missing values** in the `listed_in` column.
- The top 10 genres represent **nearly two-thirds** of all genre assignments, indicating concentration in popular categories.

---

## 6. Rating Analysis

**Most common ratings:**

| Rating | Count |
|--------|-------|
| TV-MA | 3,207 |
| TV-14 | 2,160 |
| TV-PG | 863 |

**Audience segmentation:**

| Segment | Count | Share |
|---------|-------|-------|
| Adults | 4,099 | 46.54% |
| Teens | 3,800 | 43.15% |
| Kids | 908 | 10.31% |

**Rating groups used:**

- **Kids:** G, TV-Y, TV-Y7, TV-Y7-FV, TV-G
- **Teens:** PG, TV-PG, PG-13, TV-14
- **Adults:** TV-MA, R, NC-17, NR, UR

**Key findings:**

- **TV-MA** is the single most common rating, reinforcing the platform's focus on mature content.
- **Adult** and **Teen** segments together account for **~90%** of the catalog; **Kids** content is a smaller niche at **~10%**.
- Only **4 titles** have missing ratings, making rating-based analysis highly reliable.

---

## 7. Business Insights

1. **Film-first catalog strategy** — With Movies at ~70% of titles, Netflix's library in this dataset prioritizes film over series, though TV Shows remain a substantial secondary pillar.

2. **Peak expansion in 2019** — The surge to 1,999 titles added in 2019 marks the height of catalog growth; subsequent declines may reflect market saturation or a strategic pivot toward quality over quantity.

3. **US-led, globally sourced content** — The United States drives the largest share of production, but 123 countries contribute content, supporting both domestic appeal and international reach.

4. **International and drama-heavy offerings** — Top genres point to strong investment in global storytelling (International Movies/TV Shows) and emotionally driven content (Dramas).

5. **Mature-audience focus** — Nearly half of titles target adult viewers (TV-MA, R, etc.), with teen content as a close second; kids' programming is a smaller but dedicated segment.

6. **Data quality enables deeper analytics** — Clean rating and genre data, combined with resolved duplicates, provide a solid foundation for recommendations, parental controls, and dashboard reporting.

7. **Gaps in metadata** — Missing director, cast, and country fields (831+ titles) limit person-based and regional deep-dives; enriching these fields would unlock further analysis.

---

*Results generated from `data/processed/netflix_cleaned.csv` using Python (pandas, matplotlib).*
