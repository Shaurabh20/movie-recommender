# 🎬 Movie Recommendation Engine

A command-line interactive movie recommendation system built from scratch using **Pandas** and **NumPy**. 

This project demonstrates **Item-Based Collaborative Filtering**. Instead of recommending movies based on superficial attributes like genres or directors, it analyzes user behavior: *"Users who rated Movie A highly also rated Movie B highly, therefore they are statistically similar."*

---

## 🚀 Features

* **Automated Data Pipeline:** Automatically downloads and extracts the MovieLens 100k dataset on the first run, keeping the repository lightweight.
* **Matrix Operations:** Uses Pandas pivot tables and NumPy vectorization to build a sparse User-Item matrix efficiently.
* **Pearson Correlation:** Calculates mathematical similarity between movies based on user rating patterns while gracefully handling sparse data warnings.
* **Interactive CLI:** Includes a custom search function with string-matching to help users find exact movie titles.
* **Formatted Console Output:** Uses `tabulate` to render clean, readable ASCII data grids directly in the terminal.
* **Dynamic Data Visualization:** Generates auto-scaling horizontal bar charts using Matplotlib, featuring automatic text-wrapping for long movie titles to prevent visual distortion.

---

## 🛠️ Tech Stack

* **Python 3**
* **Pandas** (Data manipulation, merging, pivot tables, and pairwise correlation)
* **NumPy** (Array math, dynamic axis generation)
* **Matplotlib** (Data visualization)
* **Tabulate** (Terminal table formatting)

---

## 📂 Project Structure

```
|- main.py
|- data_loader.py
|- recommender.py
```

- **main.py:** The entry point and interactive command-line interface manager.
- **data_loader.py:** - Handles downloading, unzipping, and merging the raw CSV dataset.
- **recommender.py:** - The Object-Oriented engine containing the math logic, correlation matrix, and Matplotlib charting.

## Appendix

### Get Movie recommendation
- Allows users to get recommendations based on the movie they liked. It takes the id of the movie they like as an input.
- The below diagram shows the output when option 1 is selected by the user.
![Alt text](.ref/MovieSearchOption1.png)
- The recommendation chart is shown to the user, a sample is shown below:
![Alt text](.ref/MovieRecommendationChart.png)

### Search movie
- Allows users to search movie based on the keywords provided by them. 
- The output for the option can be seen below:
![Alt text](.ref/MovieSearchOption2.png)



