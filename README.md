#  Product Price Tracker (Selenium + Python)

A Python automation project that tracks product prices on e-commerce sites (like Amazon or Flipkart) using **Selenium WebDriver** and saves the data to a CSV file.  
No manual ChromeDriver setup required — handled by `webdriver-manager`.


##  Features
- Tracks product name and current price  
- Automatically saves price logs with timestamps  
- Alerts when price drops below a target value  
- Uses Selenium for live data extraction  
- Exports to CSV for later analysis



## 🗂 Folder Structure
product_price_tracker/
├── main.py
├── requirements.txt
├── data/
│ └── price_log.csv
└── README.md

yaml
Copy code



##  Setup & Run

### 1️⃣ Install dependencies
bash
pip install -r requirements.txt
2️⃣ Update your product link
Open main.py and replace:

python
Copy code
PRODUCT_URL = "https://www.amazon.in/dp/B0BDK62PDX"
with your chosen product URL.

3️⃣ Run the script
bash
Copy code
python main.py
The script opens the browser, fetches the price, and stores it in data/price_log.csv.

📊 Output Example (price_log.csv)
Timestamp	Product	Price
2025-11-05 10:35:22	Apple iPhone 14 (128GB)	56999
2025-11-05 10:40:33	Apple iPhone 14 (128GB)	54999

🔔 Next Steps (Enhancements)
 Send email/SMS alert when price drops below target

 Schedule script to run daily via cron/Task Scheduler

 Add multi-product tracking

 Build a simple dashboard using Streamlit

🧠 Skills Learned
Web automation & scraping with Selenium

Dynamic content handling

CSV data management with pandas

Automation logic (alerts & monitoring)

🪪 License
Licensed under the MIT License.

yaml
Copy code



## 🧠 Learning Outcomes
By completing this project, you’ll understand:
- How to extract dynamic data from websites
- How to store historical data for analysis
- How to automate monitoring tasks (a key skill for AI agent pipelines)



Would you like me to make this project **auto-run daily** (using Python scheduling or Task Scheduler) and **send an alert via email or Telegram bot** when the price drops below your target?  
That would be a perfect bridge to your **next step: AI-powered automation agents.**