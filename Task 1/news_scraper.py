import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

def scrape_news():
    url = "https://www.bbc.com/news"
    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")
    headlines = soup.find_all("h3")

    data = []

    for headline in headlines:
        text = headline.get_text().strip()
        if text:
            data.append({
                "headline": text,
                "date": datetime.now().strftime("%Y-%m-%d")
            })

    df = pd.DataFrame(data)
    df.to_csv("news_data.csv", index=False)
    print("News data scraped and saved successfully!")

if __name__ == "__main__":
    scrape_news()
