import requests
from bs4 import BeautifulSoup

def scrape_headlines():
    url = "https://www.bbc.com/news"  # Example news website
    output_file = "headlines.txt"

    try:
        # Send GET request with a User-Agent
        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()  # Raise exception for bad responses

        # Parse the HTML content
        soup = BeautifulSoup(response.text, "html.parser")

        # Extract all <h2> elements (commonly used for headlines)
        headlines = soup.find_all("h2")

        # Save headlines to file
        with open(output_file, "w", encoding="utf-8") as f:
            for h in headlines:
                text = h.get_text(strip=True)
                if text:  # avoid empty headlines
                    print(text)   # print to console
                    f.write(text + "\n")

        print(f"\n✅ Headlines saved to {output_file}")

    except Exception as e:
        print("❌ Error:", e)


if __name__ == "__main__":
    scrape_headlines()
