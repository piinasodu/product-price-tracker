
A simple yet powerful web scraping project that extracts quotes, authors, and tags from [Quotes to Scrape](https://quotes.toscrape.com) using Selenium WebDriver  with automatic ChromeDriver management via `webdriver-manager`.



 Project Overview

This project automates the process of browsing through all pages of the "Quotes to Scrape" website and collects:

- 📝 Quote text 
- 👤 Author name 
- 🏷️ Associated Tags
The collected data is saved in a structured **CSV file** for analysis or reuse.



 Folder Structure

quotes_scraper/
│
├── main.py # Main Selenium scraping script
├── requirements.txt # Required dependencies
├── data/
│ └── quotes.csv # Output CSV (auto-generated)
└── README.md # Project documentation

yaml
Copy code



⚙️ Tech Stack

| Component | Description |
|------------|-------------|
| **Language** | Python 3.8+ |
| **Automation Library** | Selenium |
| **Driver Management** | webdriver-manager |
| **Data Handling** | pandas |



🧩 Features

✅ Scrapes all pages automatically  
✅ Extracts quote text, author, and tags  
✅ Handles “Next Page” navigation dynamically  
✅ Exports clean data to CSV  
✅ Works without manually downloading ChromeDriver  



 🧠 How It Works

1. Launches a Chrome browser using Selenium WebDriver.  
2. Navigates to [quotes.toscrape.com](https://quotes.toscrape.com).  
3. Extracts quotes, authors, and tags from each page.  
4. Clicks the **Next** button until no more pages remain.  
5. Saves all data into `data/quotes.csv`.


💻 Installation & Usage

### 1️⃣ Clone or Download the Repository
bash
git clone https://github.com/yourusername/quotes_scraper.git
cd quotes_scraper
2️⃣ Install Dependencies
Make sure you have Python 3 installed, then run:

bash
Copy code
pip install -r requirements.txt
3️⃣ Run the Scraper
bash
Copy code
python main.py
The browser will open, extract data page by page, and close automatically when finished.

📊 Output Example
Example data saved to data/quotes.csv:

Quote	Author	Tags
“The world as we have created it is a process of our thinking.”	Albert Einstein	change, deep-thoughts, thinking, world
“It is our choices, Harry, that show what we truly are.”	J.K. Rowling	abilities, choices

🧰 Requirements
Python 3.8 or above

Google Chrome browser installed

Internet connection (for webdriver-manager to fetch ChromeDriver)

🧼 Cleanup
If you ever want to clear old data:

bash
Copy code
rm data/quotes.csv
🧪 Future Enhancements
 Add author filtering (scrape only specific authors)

 Include logging & progress bar (e.g., tqdm)

 Export to JSON or Excel

 Add command-line arguments for flexibility

👨‍💻 Author
karthikeya
Python Automation & Web Scraping Enthusiast
📧 piinasodu@gmail.com
🌐 https://github.com/piinasodu/

🪪 License
This project is licensed under the MIT License — feel free to use and modify for your learning or portfolio projects.

⭐ If you found this project helpful, consider giving it a star on GitHub!

yaml
Copy code



Would you like me to make a GitHub-ready version (with emojis, badges, and code syntax highlighting for better visuals)?  
It’ll look amazing on your profile or resume project section.