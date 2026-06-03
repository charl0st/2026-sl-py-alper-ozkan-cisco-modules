# pip install requests beautifulsoup4 textblob matplotlib
import matplotlib
import matplotlib.pyplot as plt
import requests
from bs4 import BeautifulSoup
from textblob import TextBlob
import collections

matplotlib.use('Agg')


def analyze_webpage_sentiment(url):
    """
    Fetches the text content of a webpage, analyzes its sentiment,
    and visualizes the sentiment and word frequency.
    """
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)

        soup = BeautifulSoup(response.content, 'html.parser')
        text = ' '.join([p.text for p in soup.find_all('p')])  # Extract all text from <p> tags

        if not text.strip():
            print("No text content found on the webpage.")
            return

        blob = TextBlob(text)
        sentiment = blob.sentiment.polarity

        print(f"Sentiment Polarity: {sentiment}")

        if sentiment > 0.1:
            print("The text is generally positive.")
        elif sentiment < -0.1:
            print("The text is generally negative.")
        else:
            print("The text is generally neutral.")

        # Word frequency analysis
        words = [word.lower() for word in blob.words if word.isalpha()]
        word_counts = collections.Counter(words)
        most_common_words = word_counts.most_common(10)  # Top 10 words

        # Visualization
        labels, values = zip(*most_common_words)
        plt.figure(figsize=(10, 5))
        plt.bar(labels, values)
        plt.xlabel("Words")
        plt.ylabel("Frequency")
        plt.title("Top 10 Word Frequencies")
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig("word_frequencies.png")  # Save the plot

        # Sentiment visualization
        plt.figure(figsize=(6, 4))
        plt.bar(["Sentiment"], [sentiment])
        plt.ylabel("Sentiment Polarity")
        plt.title("Sentiment Analysis")
        plt.ylim(-1, 1)
        plt.tight_layout()
        plt.savefig("sentiment.png")  # Save the plot

    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    page_url = input("Enter a URL to analyze: ")
    analyze_webpage_sentiment(page_url)
