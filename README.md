# Netflix Data Analysis (Python)

Exploratory data analysis of Netflix's catalogue of movies and TV shows, using pandas for cleaning and matplotlib for visualization.

## Questions Explored
- How many titles are movies and how many are TV shows?
- Which content ratings are most common?
- How long are Netflix movies?
- How has the number of titles changed by release year?
- Which countries produce the most content?

## Key Findings
- **Movies outnumber TV shows**: roughly 5,700 movies compared to about 2,300 TV shows in the cleaned data.
- **Most content is for mature audiences**: TV-MA (36.8%) and TV-14 (24.2%) together make up about 61% of titles.
- **Most movies run 90 to 110 minutes**, with the highest count around 90 to 100 minutes.
- **Content grew sharply after 2010** and peaked around 2018 (about 1,040 titles released that year).
- **The United States leads by a wide margin** (about 2,800 titles), followed by India (about 970) and the United Kingdom.
- Movie releases peaked around 2017, while TV show releases peaked later, around 2020.

## Charts
![Movies vs TV Shows](movies_vs_tvshows.png)
![Content Ratings](Content_Ratings_pie.png)
![Movie Duration](movie_duration_histogram.png)
![Release Year](release_year_scatterdiagram.png)
![Top 10 Countries](top10_countries.png)
![Movies and TV Shows Over Time](movies_tv_shows_comparison.png)

## Tools Used
Python, pandas, matplotlib

## How to Run
1. Install Python 3 and the libraries: pip install pandas matplotlib
2. Keep main.py and netflix_titles.csv in the same folder
3. Run: python main.py
4. The charts are saved as PNG images in the same folder

## Notes
Rows with missing type, release year, rating, country or duration were removed before analysis, so the counts are lower than in the full dataset.

## Future Improvements
- Group very small rating categories into "Other" in the pie chart
- Split titles with several countries so each country is counted
- Add genre analysis
