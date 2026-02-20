import json

from bs4 import BeautifulSoup
import requests

def fetch_quotes():
    '''
    Fetches quotes and authors from https://quotes.toscrape.com/
    '''
    # Keep fetching until there are no longer quotes to fetch
    page = 1
    results = []
    while True:
        url = f"https://quotes.toscrape.com/page/{page}"
        r = requests.get(url)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, 'html.parser')
        data = soup.find_all(class_='quote')
        if not data:
            break
        print(f"Loading page {page}...")
        results.extend(extract_quote_and_author(data)) # List of dictionaries containing authors and quotes
        page += 1
    return results

def extract_quote_and_author(items):
    '''
    Given a BeautifulSoup object containing a page with quotes and authors,
    extract and returns a list of dictionaries with the quotes and authors.
    
    :param items: a BeautifulSoup object containing a page with
    quotes and authors ex) https://quotes.toscrape.com/page/10/
    '''
    results = []
    for item in items:
        quote = item.find_all(class_="text")[0].string\
            .replace('“', "")\
            .replace('”', "") # Remove the quotation signs
        author = item.find_all(class_="author")[0].string
        results.append({
            "quote": quote,
            "author": author,
        })
    return results

def write_to_json(list):
    '''
    Save the extracted quotes and authors to quotes.json file/ 
    
    :param list: list of dictionaries containing quotes and authors
    '''
    with open("quotes.json", "w", encoding="utf-8") as f:
        print("Writing to JSON file...")
        json.dump(list, f, indent=2)


def main():
    quotes_and_authors = fetch_quotes()
    write_to_json(quotes_and_authors)

if __name__ == "__main__":
    main()