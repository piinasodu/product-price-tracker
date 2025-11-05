import time
import pandas as pd
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

PRODUCT_URL = "https://www.amazon.in/U-S-POLO-ASSN-Regular-USSHTFX0057_Blue/dp/B0BNMVRGXL/ref=sr_1_1?crid=1G3SD2GP7DG8G&dib=eyJ2IjoiMSJ9.ZwUu_usxqrcm5YnCp8dydikqB6E-_n-tDC8hnHRRmHihw2KGlRXCs_J25zSj7jmSKGpb4yCKWFDlPbtm0zOCEddnFZppDn_RXs7_eA59mQTz6fQhX_llE4T_UeoOuK8T1BUmE_cY05YFo5h2YKtYF34LooMA22ECLAzZs8-hDDnDNjYM7e-ntj9TeEx3TStcAhOFt3KwuESrmG-fUFXQPqBpzhz4ZUYhEE3iR4a7CSjJSYqCPLZo_kpS9OT5kf5NGy9igDVG5j94H5ZmlMMjzaBb52YhQ03Nbhwy2Z_D9Vo.QktMDiYQlN4T8VgYj2x-ns0DloO5YNkbWRL29-6kS7E&dib_tag=se&keywords=shirt+for+man&psr=EY17&qid=1762349933&s=todays-deals&sprefix=shi%2Ctodays-deals%2C267&sr=1-1"  
TARGET_PRICE = 50000  
WAIT_TIME = 5 
CSV_PATH = "data/price_log.csv"



driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get(PRODUCT_URL)
driver.maximize_window()
time.sleep(WAIT_TIME)

try:
    
    title = driver.find_element(By.ID, "productTitle").text.strip()
    price_text = driver.find_element(By.CLASS_NAME, "a-price-whole").text.strip().replace(",", "")
    price = int(price_text)

    print(f" {title}")
    print(f" Current Price: ₹{price}")

   
    data = {
        "Timestamp": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
        "Product": [title],
        "Price": [price]
    }

    df = pd.DataFrame(data)

    
    try:
        old_df = pd.read_csv(CSV_PATH)
        df = pd.concat([old_df, df], ignore_index=True)
    except FileNotFoundError:
        pass

    df.to_csv(CSV_PATH, index=False)
    print(" Price logged successfully!")

  
    if price <= TARGET_PRICE:
        print(f" karthik price is cheaper than you think ₹{TARGET_PRICE}!")

except Exception as e:
    print(" Error fetching product details:", e)

finally:
    driver.quit()
