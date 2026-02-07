from flask import Flask, render_template
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

app = Flask(__name__)

def get_lazada_data():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")

    from selenium.webdriver.chrome.service import Service
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    url = "https://www.lazada.vn/catalog/?q=l%E1%BA%A1p%20x%C6%B0%E1%BB%9Fng"
    driver.get(url)

    products = driver.find_elements(By.CSS_SELECTOR, ".Bm3ON")

    data = []

    for product in products[:10]:
        try:
            title = product.find_element(By.CSS_SELECTOR, ".RfADt").text
            price = product.find_element(By.CSS_SELECTOR, ".ooOxS").text
            img = product.find_element(By.CSS_SELECTOR, "img").get_attribute("src")
            link = product.find_element(By.TAG_NAME, "a").get_attribute("href")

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
    products = get_lazada_data()
    return render_template("index.html", products=products)

if __name__ == "__main__":
    app.run(debug=True)
