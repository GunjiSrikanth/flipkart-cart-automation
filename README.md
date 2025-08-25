# 🛒 Flipkart Cart Automation

This project automates the process of searching and adding products to the cart on [Flipkart](https://www.flipkart.com) using Python and Selenium WebDriver. It simulates real user interactions like searching for items, selecting products, and adding them to the cart, then generates a report showing which items were successfully added.

---

## 🚀 Features

- ✅ Manual login support (safer and avoids hardcoding credentials)
- 🔍 Dynamic product search (e.g., “men shoes”, “women clothes”)
- 🛒 Opens first 2 product pages per category and attempts to add to cart
- 📋 Tracks success/failure per product
- 📝 Generates a detailed cart report (`flipkart_cart_report.txt`)

---

## 🧰 Tech Stack

- **Python 3.11+**
- **Selenium WebDriver**
- **ChromeDriver**
- XPath Selectors
- CLI Input
- File I/O (text-based reporting)

---

## 📦 Setup Instructions

### 1. Install Python dependencies

```bash
pip install selenium
2. Download ChromeDriver matching your Chrome version
Place it in the same folder as the script or update its path in the code.

3. Run the Script
bash
Copy code
python flipkart_bot_with_report.py
The script will:

Launch Flipkart in a Chrome window

Wait for you to log in manually

Search and add items from two categories

Show a success/failure report in console and save to file

📁 Project Structure
bash
Copy code
flipkart-cart-automation/
├── flipkart_bot_with_report.py       # Main script
├── chromedriver.exe                  # Chrome driver (optional to include in repo)
├── flipkart_cart_report.txt          # Auto-generated report
└── README.md                         # This file
📄 Example Output (Console)
yaml
Copy code
🔍 Searching for: men shoes
✅ Added: Nike Air Max 2023
✅ Added: Adidas Casual Sneakers

🔍 Searching for: women clothes
✅ Added: Biba Kurti Set
❌ Failed to add: SareeMall Designer Saree

📋 Report Summary:
1. [men shoes] Nike Air Max 2023 - Added
2. [men shoes] Adidas Casual Sneakers - Added
3. [women clothes] Biba Kurti Set - Added
4. [women clothes] SareeMall Designer Saree - Failed

📝 Report saved to 'flipkart_cart_report.txt'
📌 Disclaimer
This project is intended for educational/testing purposes only.
Please use responsibly and respect Flipkart's terms of service.

👨‍💻 Author
Srikanth Gunji
🔗 LinkedIn
💻 GitHub