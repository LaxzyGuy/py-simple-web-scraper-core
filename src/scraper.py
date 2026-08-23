import urllib.request
import re

def scrape_headlines(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req) as res:
            html = res.read().decode('utf-8')
            headlines = re.findall(r"<title>(.+?)</title>", html)
            print("Found Page Title:", headlines[0] if headlines else "None")
    except Exception as e:
        print("Scrape failed:", e)

if __name__ == "__main__":
    scrape_headlines("https://news.ycombinator.com")
