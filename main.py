from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

base_url = "https://quotes.toscrape.com"
driver.get(base_url)
driver.maximize_window()

all_data = []

while True:
    
    quotes = driver.find_elements(By.CLASS_NAME, "quote")
    
    for quote in quotes:
        text = quote.find_element(By.CLASS_NAME, "text").text
        author = quote.find_element(By.CLASS_NAME, "author").text
        tags = [tag.text for tag in quote.find_elements(By.CLASS_NAME, "tag")]
        
        all_data.append({
            "Quote": text,
            "Author": author,
            "Tags": ", ".join(tags)
        })
    
 
    try:
        next_button = driver.find_element(By.CSS_SELECTOR, "li.next > a")
        next_button.click()
        time.sleep(1) 
    except:
        print("No more pages.")
        break


driver.quit()


df = pd.DataFrame(all_data)
df.to_csv("data/quotes.csv", index=False)

print(" Scraping complete! Data saved to data/quotes.csv")
