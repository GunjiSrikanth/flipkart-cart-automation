from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

CHROME_DRIVER_PATH = r"C:\Users\srikanth gunji\selenium\chromedriver.exe"  
WAIT_TIME = 20  
NUM_ITEMS = 2   

options = webdriver.ChromeOptions()
options.add_experimental_option("excludeSwitches", ["enable-logging"])  
driver = webdriver.Chrome(service=Service(CHROME_DRIVER_PATH), options=options)
wait = WebDriverWait(driver, WAIT_TIME)

driver.get("https://www.flipkart.com")
driver.maximize_window()

try:
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), '✕')]"))).click()
except:
    pass

input("👉 Please log in to Flipkart manually in the browser, then press ENTER to continue...")

report = []

def search_and_add_to_cart(search_term):
    print(f"\n🔍 Searching for: {search_term}")
    
    search_box = wait.until(EC.presence_of_element_located((By.NAME, "q")))
    search_box.clear()
    search_box.send_keys(search_term)
    search_box.send_keys(Keys.RETURN)

    time.sleep(4)  

    
    product_links = driver.find_elements(By.XPATH, "//a[contains(@href, '/p/') and @rel='noopener noreferrer']")
    count = 0

    for link in product_links:
        if count >= NUM_ITEMS:
            break

        href = link.get_attribute('href')
        title = link.text.strip().split('\n')[0]  

        if href:
            driver.execute_script("window.open(arguments[0]);", href)
            driver.switch_to.window(driver.window_handles[1])

            try:
                
                add_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Add to cart')]")))
                add_btn.click()
                print(f"✅ Added: {title or 'Unknown Item'}")
                report.append({
                    'category': search_term,
                    'title': title or 'Unknown Item',
                    'status': 'Added'
                })
                count += 1
                time.sleep(2)
            except:
                print(f"❌ Failed to add: {title or 'Unknown Item'}")
                report.append({
                    'category': search_term,
                    'title': title or 'Unknown Item',
                    'status': 'Failed'
                })
            finally:
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
        time.sleep(2)


search_and_add_to_cart("men shoes")
search_and_add_to_cart("women clothes")


print("\n📋 Report Summary:")
for i, item in enumerate(report, 1):
    print(f"{i}. [{item['category']}] {item['title']} - {item['status']}")


with open("flipkart_cart_report.txt", "w", encoding="utf-8") as f:
    f.write("🛒 Flipkart Cart Automation Report\n\n")
    for i, item in enumerate(report, 1):
        f.write(f"{i}. [{item['category']}] {item['title']} - {item['status']}\n")

print("\n📝 Report saved to 'flipkart_cart_report.txt'")


time.sleep(5)
driver.quit()
