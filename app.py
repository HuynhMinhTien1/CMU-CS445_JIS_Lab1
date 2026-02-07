from flask import Flask, render_template
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

app = Flask(__name__)

def setup_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-blink-features=AutomationControlled")
    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=options)

# ================= LAZADA =================
def get_lazada_data():
    driver = setup_driver()
    driver.get("https://www.lazada.vn/catalog/?q=l%E1%BA%A1p%20x%C6%B0%E1%BB%9Fng")
    time.sleep(5)

    products = driver.find_elements(By.CSS_SELECTOR, ".Bm3ON")
    data = []

    for product in products:
        try:
            title = product.find_element(By.CSS_SELECTOR, ".RfADt").text
            price = product.find_element(By.CSS_SELECTOR, ".ooOxS").text
            img = product.find_element(By.TAG_NAME, "img").get_attribute("src")
            link = product.find_element(By.TAG_NAME, "a").get_attribute("href")

            data.append({
                "title": title,
                "price": price,
                "img": img,
                "link": link,
                "source": "Lazada"
            })

            if len(data) == 5:
                break
        except:
            continue

    driver.quit()
    return data

# ================= TIKI =================
def get_tiki_data():
    driver = setup_driver()
    driver.get("https://tiki.vn/search?q=l%E1%BA%A1p+x%C6%B0%E1%BB%9Fng")
    time.sleep(8)

    items = driver.find_elements(By.XPATH, "//a[contains(@href,'/p/')]")
    data = []

    for item in items:
        try:
            title = item.get_attribute("title")
            link = item.get_attribute("href")
            img = item.find_element(By.TAG_NAME, "img").get_attribute("src")

            price_el = item.find_elements(By.XPATH, ".//span[contains(text(),'₫')]")
            price = price_el[0].text if price_el else "Đang cập nhật"

            if title and img and img.startswith("http"):
                data.append({
                    "title": title,
                    "price": price,
                    "img": img,
                    "link": link,
                    "source": "Tiki"
                })

            if len(data) == 5:
                break
        except:
            continue

    driver.quit()
    return data

# ================= ROUTE =================
@app.route("/")
def home():

    products = get_tiki_data() + get_lazada_data()   # gộp 2 bên
    return render_template("index.html", products=products)

if __name__ == "__main__":
    app.run(debug=True)
