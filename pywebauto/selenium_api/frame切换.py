import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("file:///D:/app/%E7%99%BE%E5%BA%A6%E7%BD%91%E7%9B%98/download/1-%E5%9F%BA%E7%A1%80%E5%85%A5%E9%97%A8%E8%AF%BE%E4%BB%B6/9-UI%E8%87%AA%E5%8A%A8%E5%8C%96/pagetest/%E6%B3%A8%E5%86%8C%E5%AE%9E%E4%BE%8B.html")

time.sleep(1)

driver.find_element(By.CSS_SELECTOR,"#userA").send_keys("admin")

time.sleep(2)
# 主页面切换到页面A
# driver.switch_to.frame("idframe1")      # 根据id来切换
driver.switch_to.frame(driver.find_element(By.CSS_SELECTOR,"#idframe1"))
driver.find_element(By.CSS_SELECTOR,"#userA").send_keys("adminA")

# 页面切换回主页面
driver.switch_to.default_content()

time.sleep(2)
driver.switch_to.frame("myframe2")          # 根据name切换

time.sleep(1)
driver.find_element(By.CSS_SELECTOR,"#userA").send_keys("adminB")


time.sleep(1)

driver.quit()


