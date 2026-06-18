import requests
from bs4 import BeautifulSoup
import csv

def scrape_quotes():
    url = "https://quotes.toscrape.com/tag/humor/"
    
    try:
        print(f"Connecting to {url}...")
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')
        
        quote_elements = soup.find_all('div', class_='quote')
        
        scraped_data = []

        print("Extracting data...")
        for element in quote_elements:
            text = element.find('span', class_='text').get_text()
            author = element.find('small', class_='author').get_text()
            
            scraped_data.append({
                'quote': text,
                'author': author
            })
        save_to_csv(scraped_data)

    except requests.exceptions.RequestException as e:
        print(f"An error occurred while fetching the page: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def save_to_csv(data):
    filename = "scraped_quotes.csv"
    fields = ['quote', 'author']

    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fields)
            
            # Write the header row
            writer.writeheader()
            
            # Write the data rows
            writer.writerows(data)
            
        print(f"Successfully saved {len(data)} quotes to '{filename}'.")
    
    except IOError as e:
        print(f"Error writing to file: {e}")

if __name__ == "__main__":
    scrape_quotes()