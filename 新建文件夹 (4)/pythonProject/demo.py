import time

from selenium import webdriver


def test_demo():
    driver=webdriver.Chrome()

    driver.get("http://192.168.10.139/Home/Index/index.html")

    # cookie_value=driver.get_cookie("PHPSESSID")
    #
    # print(cookie_value["value"])

    driver.add_cookie({"name": "uname", "value": "18871312921"})

    driver.refresh()


    time.sleep(100)