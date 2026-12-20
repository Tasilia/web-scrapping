from pprint import pprint

from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Определяем список ключевых слов:
KEYWORDS = ["дизайн", "фото", "web", "python", "AirPods"]


def wait_element(browser, delay=5, by=By.CSS_SELECTOR, value=None):
    return WebDriverWait(browser, delay).until(
        EC.presence_of_element_located((by, value))
    )


options = ChromeOptions()
options.add_argument("--headless")
driver = Chrome(options)

url = "https://habr.com/ru/articles/"
driver.get(url)

articles_list = wait_element(driver, value="div.tm-articles-list")
articles = articles_list.find_elements(
    By.CSS_SELECTOR, "article.tm-articles-list__item"
)

correct_articles = []
for article in articles:
    for word in KEYWORDS:
        if word in article.text:
            date = wait_element(article, value="time").get_attribute("title")
            title_obj = wait_element(article, value="a.tm-title__link")
            title = title_obj.text.strip()
            link = title_obj.get_attribute("href")
            correct_articles.append({"title": title, "date": date, "link": link})
            break

pprint(correct_articles)
