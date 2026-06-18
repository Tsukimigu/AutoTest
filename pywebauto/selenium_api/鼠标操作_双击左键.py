import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("file:///D:/app/%E7%99%BE%E5%BA%A6%E7%BD%91%E7%9B%98/download/1-%E5%9F%BA%E7%A1%80%E5%85%A5%E9%97%A8%E8%AF%BE%E4%BB%B6/9-UI%E8%87%AA%E5%8A%A8%E5%8C%96/pagetest/%E6%B3%A8%E5%86%8CA.html")

time.sleep(1)
# 定位需要单击的元素
element = driver.find_element(By.CSS_SELECTOR,"[name='userA']")
element.send_keys("admin")

# 实例化对象
action = ActionChains(driver)
# 调用并执行
action.double_click(element).perform()

time.sleep(1)

driver.quit()


