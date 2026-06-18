import time

from selenium import webdriver

driver = webdriver.Chrome()

driver.maximize_window()
driver.get("http://www.baidu.com")

time.sleep(2)
driver.add_cookie({"name":"BDUSS","value":"zNvMU5PT0F2b25pZm44ZXBnWmlQSFF4Vi1TeXY0b1UwWnVJM2xqMFJHUVBjZGRvSUFBQUFBJCQAAAAAAAAAAAEAAAA8yqRfz~LN-c3tAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA~kr2gP5K9oQ"})

time.sleep(2)

driver.refresh()

time.sleep(2)

driver.quit()