import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

url = "https://www.imdb.com/chart/top/"
driver.get(url)
time.sleep(4)

# Scroll to load all movie rows
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(3)

movies = []
years = []
ratings = []
ranks = []

rows = driver.find_elements(By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item")

print("Movies found:", len(rows))

for i, row in enumerate(rows, start=1):
    try:
        # Title
        title_block = row.find_element(By.CSS_SELECTOR, "h3.ipc-title__text")
        raw_title = title_block.text

        # Example: "81. Dr. Strangelove"
        if ". " in raw_title:
            rank_num, title = raw_title.split(". ", 1)
            rank = int(rank_num)
        else:
            continue

        # Year
        year = row.find_element(By.CSS_SELECTOR, "span.cli-title-metadata-item").text

        # Rating
        rating = row.find_element(By.CSS_SELECTOR, "span.ipc-rating-star--rating").text

        # Save all
        movies.append(title)
        years.append(year)
        ratings.append(rating)
        ranks.append(rank)

    except Exception as e:
        print("Skip row due to error:", e)
        continue

# Create DataFrame
df = pd.DataFrame({
    "Rank": ranks,
    "Movie Title": movies,
    "Year": years,
    "IMDb Rating": ratings
})

# 🔥 FIX: Sort movies in correct order (1 → 250)
df = df.sort_values(by="Rank")

# Save CSV
df.to_csv("imdb_top_250.csv", index=False)

print("\nSUCCESS! → imdb_top_250.csv created in correct order 🎉")

driver.quit()
