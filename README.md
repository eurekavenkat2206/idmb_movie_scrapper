# 🎬 IMDb Movie Scraper (Python + Selenium)

A Python-based automated system to scrape IMDb Top 250 movie details including Rank, Title, Year, and IMDb Rating. Uses Selenium for dynamic page loading and Pandas for data extraction + CSV export.

## 🎯 Objective

- Automate extraction of IMDb Top 250 movie data  
- Retrieve Rank, Title, Year, Rating  
- Reduce manual data collection  
- Create structured datasets for analysis  
- Build a scalable scraping system  

## 📌 Scope

- Scraping IMDb Top 250 (publicly available data)  
- Dynamic loading + auto-scrolling  
- CSV export for analysis  
- Data cleaning & sorting  
- Extendable to collect cast, genre, description  

## ⭐ Key Features

- Dynamic scraping using Selenium  
- Extracts title, year, rating, rank  
- Headless browser option  
- CSV export included  
- Architecture ready for expansion (cast, genres, etc.)  

## 🛠 Tech Stack

- Python  
- Selenium WebDriver  
- WebDriver Manager  
- Pandas  
- Chrome Browser  

## ▶️ How to Run

### Step 1: Install required libraries  
```
pip install selenium pandas webdriver-manager
```

### Step 2: Run the script  
```
python rating_scrapper.py
```

## 📁 Output

A CSV file will be created:

```
imdb_top_250.csv
```

Contains:

- Rank  
- Movie Title  
- Release Year  
- IMDb Rating  

## 📄 Documentation

Full project documentation is included in the `/documentation` folder.
