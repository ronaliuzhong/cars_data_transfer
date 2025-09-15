import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import urllib.parse

df = pd.read_excel('merged_with_all_ratings_and_patents_v8.xlsx')

missing = df[df['edmunds_consumer_ratings'].isna()]
missing = missing[missing['year'] >= 2008]
missing = missing.drop_duplicates(subset=["brand", "model", "year"])
missing = missing[missing["powertrain"]==("ice")]


def format_for_url(text):
    return urllib.parse.quote(text.lower().replace(' ', "-"))

#looping through missing entries
ratings_data = []
for index, row in missing.iterrows():

    # format data
    brand = format_for_url(row['brand'])
    model = format_for_url(row['model'])
    year = str(row['year'])
    powertrain = row['powertrain']

    # create url
    url = f"https://www.edmunds.com/{brand}/{model}/{year}/"

    print(f"fetching {url}")

    try:
        r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        if r.status_code != 200:
            print(f"Failed to retrieve {url}, status code: {r.status_code}")
            continue
        soup = BeautifulSoup(r.text, 'html.parser')

        rating_element = soup.find("span", {"class": "heading-3 me-0_5"})
        num_ratings_element = soup.find("div", {"class": "reviews-count medium text-cool-gray-40"})

        if rating_element and num_ratings_element:
            rating = rating_element.text.strip().split()[0]
            num_ratings = num_ratings_element.text.strip().split()[0].replace(",", "")
            rating = float(rating)
            num_ratings = int(num_ratings)
        else:
            rating = None
            num_ratings = None

        ratings_data.append({
            "brand": row["brand"],
            "model": row["model"],
            "year": row["year"],
            "edmunds_consumer_ratings": rating,
            "num_consumer_ratings": num_ratings
        })

        time.sleep(1)

    except Exception as e:
        print(f"Error fetching {url}: {e}")
        continue

scraped_df = pd.DataFrame(ratings_data)

merged = df.merge(scraped_df,
                  on=["brand", "model", "year", "powertrain"],
                  how="left",
                  suffixes=("", "_scraped"))

for col in ["edmunds_consumer_ratings", "num_consumer_ratings"]:
    merged[col] = merged[col].fillna(merged[f"{col}_scraped"])
    # merged.drop(columns=[f"{col}_scraped"], inplace=True)

merged.to_excel("merged_with_scraped_ratings.xlsx", index=False)