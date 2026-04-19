import requests
from bs4 import BeautifulSoup

def scrape_data(url):
    try:
        res = requests.get(url, timeout=10)
        soup = BeautifulSoup(res.text, "html.parser")
        paragraphs = soup.find_all("p")
        return " ".join([p.get_text() for p in paragraphs[:10]])
    except:
        return "Failed to fetch live data."