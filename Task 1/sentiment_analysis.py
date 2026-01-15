import pandas as pd
from textblob import TextBlob
import matplotlib.pyplot as plt

# Load scraped data
df = pd.read_csv("news_data.csv")

# Sentiment Analysis
def get_sentiment(text):
    analysis = TextBlob(text)
    return analysis.sentiment.polarity

df["sentiment"] = df["headline"].apply(get_sentiment)

# Classify sentiment
def sentiment_label(score):
    if score > 0:
        return "Positive"
    elif score < 0:
        return "Negative"
    else:
        return "Neutral"

df["sentiment_label"] = df["sentiment"].apply(sentiment_label)

# Save final data
df.to_csv("sentiment_data.csv", index=False)

# Visualization
sentiment_counts = df["sentiment_label"].value_counts()

plt.figure()
sentiment_counts.plot(kind="bar")
plt.title("News Sentiment Analysis")
plt.xlabel("Sentiment")
plt.ylabel("Number of Headlines")
plt.savefig("sentiment_plot.png")
plt.show()

print("Sentiment analysis completed successfully!")
