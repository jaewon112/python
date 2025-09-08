import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from trio._subprocess_platform import windows
from webdriver_manager.chrome import ChromeDriverManager
from time import sleep

def run():
    try:
        webtoons = {}

        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        driver.get("https://www.naver.com")
        sleep(1)
        comicButton = driver.find_element(by=By.CSS_SELECTOR, value='#shortcutArea > ul > li:nth-child(9) > a')
        comicButton.click()
        sleep(1)
        windows = driver.window_handles
        driver.switch_to.window(windows[-1]) # 탭의 맨 끝에 있는것을 포커스로 잡음
        sleep(1)
        webtoonButton = driver.find_element(by=By.CSS_SELECTOR, value='#menu > li:nth-child(2) > a')
        webtoonButton.click()
        sleep(2)
        weekList = driver.find_elements(by=By.CSS_SELECTOR, value='#wrap > header > div.SubNavigationBar__snb_wrap--A5gfM > nav > ul > li > a')
        for week in weekList[1:3]:
            week.click()
            webtoons[week.text] = []
            sleep(1)
            allList = driver.find_elements(by=By.CSS_SELECTOR, value='#content > div:nth-child(1) > ul > li')
            for li in allList:
                driver.execute_script("arguments[0].scrollIntoView(true);", li)
                title = li.find_element(by=By.CSS_SELECTOR, value='div > a:nth-child(1)').text
                author = li.find_element(by=By.CSS_SELECTOR, value='div .ContentAuthor__author--CTAAP').text
                rating = li.find_element(by=By.CSS_SELECTOR, value='div > div:nth-last-child(1) > span > span').text
                img = li.find_element(by=By.CSS_SELECTOR, value='a > div > img')
                imgUrl = img.get_attribute('src')
                webtoonDict = {
                    'title': title,
                    'author': author,
                    'rating': rating,
                    'imgUrl': imgUrl,
                }
                webtoons.get(week.text).append(webtoonDict)
                sleep(0.1)
        with open('webtoon.json', 'w', encoding='utf-8') as f:
            json.dump(webtoons, f, ensure_ascii=False, indent=4)
    except Exception as e:
        print(e)

if __name__ == '__main__':
    run()