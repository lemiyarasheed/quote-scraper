import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import logging

#Setup logging
logging.basicConfig(level=logging.INFO,format='%(asctime)s-%(levelname)s-%(message)s')
def scrape_quotes(base_url="http://quotes.toscrape.com",max_pages=5):
    """Scrape quotes from the first'max_pages' pages"""
    quotes_data=[]
    page=1
    while page<=max_pages:
        url=f'{base_url}/page/{page}'
        logging.info(f"Scraping{url}")
        try:
            response=requests.get(url,timeout=10)
            response.raise_for_status() #Raise an error for bad status codes
        except requests.RequestException as e:
            logging.error(f"Failed to fetch {url}:{e}")
            break
        soup=BeautifulSoup(response.text,'lxml')
        quote_divs=soup.find_all('div',class_='quote')

        if not quote_divs:
            logging.info("No more quotes found.Stopping")
            break
        
        for quote_div in quote_divs:
            text=quote_div.find('span',class_='text').text
            author=quote_div.find('small',class_='author').text
            tags=[tag.text for tag in quote_div.find_all('a',class_='tag')]
            quotes_data.append({
                'quote':text,
                'author':author,
                'tags':', '.join(tags)
            })
        logging.info(f"Scraped{len(quote_divs)} quotes from page {page}")

        #Be polite: Wait before next request
        time.sleep(1)
        page+=1
    return quotes_data

def save_to_csv(data,filename="quotes.csv"):
    """Saved scraped data to CSV"""
    if not data:
        logging.warning("No data to save")
        return
    df=pd.DataFrame(data)
    df.to_csv(filename,index=False,encoding='utf-8')
    logging.info(f"Saved {len(data)} quotes to {filename}")

if __name__=="__main__":
    quotes=scrape_quotes(max_pages=3) #Start with 3 pages for testing
    save_to_csv(quotes)
    print("\nDone!Open quotes.csv to see the results")