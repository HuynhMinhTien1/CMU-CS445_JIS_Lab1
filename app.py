from flask import Flask, render_template
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

app = Flask(__name__)

def get_tiki_data():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-blink-features=AutomationControlled")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    driver.get("https://tiki.vn/search?q=lap+xuong")

    wait = WebDriverWait(driver, 20)
    products = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "a[data-view-id='product_list_item']")
        )
    )

    data = []

    for product in products[:10]:
        try:
            title = product.find_element(By.TAG_NAME, "h3").text
            price = product.find_element(By.CSS_SELECTOR, ".price-discount__price").text
            img = product.find_element(By.TAG_NAME, "img").get_attribute("src")
            link = product.get_attribute("href")

            data.append({
                "title": title,
                "price": price,
                "img": img,
                "link": link
            })
        except:
            continue

    driver.quit()
    return data




@app.route("/")
def home():
    products = get_tiki_data()
    return render_template("index.html", products=products)

if __name__ == "__main__":
    app.run(debug=True)
