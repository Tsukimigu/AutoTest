import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()

driver.get("file:///D:/app/%E7%99%BE%E5%BA%A6%E7%BD%91%E7%9B%98/download/1-%E5%9F%BA%E7%A1%80%E5%85%A5%E9%97%A8%E8%AF%BE%E4%BB%B6/9-UI%E8%87%AA%E5%8A%A8%E5%8C%96/pagetest/%E6%B3%A8%E5%86%8CA.html")


select= Select(driver.find_element(By.CSS_SELECTOR,"#selectA"))

time.sleep(1)

select.select_by_index(2)

time.sleep(1)

select.select_by_value("sz")

time.sleep(1)

select.select_by_visible_text("北京")


time.sleep(1)

driver.quit()


