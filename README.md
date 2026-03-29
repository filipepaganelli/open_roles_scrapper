# 🐸 Leapfrog 100 - Web Scraper

An automation script developed in Python to extract structured data from the "Leapfrog 100" list of companies and open roles. 

This project was built to tackle real-world modern Web Scraping challenges, such as bypassing login walls/paywalls, hiding browser automation traces, and handling dynamic page loading (Lazy Loading).

## ✨ Features

* **Dynamic Extraction:** Uses BeautifulSoup to parse the page structure in real-time.
* **Automated Scrolling:** Simulates human behavior by scrolling down the page to load all 100 items from the list (handling Lazy Loading).
* **Anti-Bot Bypass:** Uses advanced Selenium configurations to remove "Automated Software" flags, reducing the chances of being blocked.
* **Smart Pause (Human-in-the-loop):** The script automatically pauses execution to allow the user to log in manually and securely, resuming the scraping process with a single keystroke.
* **Data Export:** Cleans the data, removes duplicates, and exports everything cleanly into an Excel spreadsheet (`.xlsx`) using Pandas.

## 🛠️ Tech Stack

* **Python 3**
* **Selenium:** For browser automation and Microsoft Edge control.
* **BeautifulSoup4:** For HTML parsing and data extraction.
* **Pandas & Openpyxl:** For data manipulation and Excel file generation.

## 🚀 How to run the project

### Prerequisites
Make sure you have Python installed on your machine and preferably an updated version of Microsoft Edge. 

### Installation

1. Clone this repository:
   ```bash
   git clone [https://github.com/YOUR-USERNAME/open_roles_scrapper.git](https://github.com/YOUR-USERNAME/open_roles_scrapper.git)
   ```

2. Navigate to the project folder:
   ```bash
   cd open_roles_scrapper
   ```

3. Create and activate a virtual environment (recommended for Windows):
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

4. Install the required libraries:
   ```bash
   pip install selenium webdriver-manager beautifulsoup4 pandas openpyxl
   ```

### Execution

1. Run the main script in your terminal:
   ```bash
   python scrap.py
   ```

2. The Edge browser will open automatically.
3. Log in to the Leapfrog platform manually.
4. Return to your terminal and press **ENTER**.
5. The bot will automatically handle the redirection, scroll the page, and save the data in the project's root folder.

## ⚠️ Note
If your network or system blocks the automatic webdriver download, you will need to manually download the `msedgedriver.exe` compatible with your Edge version and place it in the exact same folder as the script.
