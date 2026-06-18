import time

from selenium import webdriver
from selenium.webdriver.common.by import By

# 1.点击alert弹出框
# 2.切换聚焦页面，输入用户

driver = webdriver.Chrome()

driver.get("file:///D:/app/%E7%99%BE%E5%BA%A6%E7%BD%91%E7%9B%98/download/1-%E5%9F%BA%E7%A1%80%E5%85%A5%E9%97%A8%E8%AF%BE%E4%BB%B6/9-UI%E8%87%AA%E5%8A%A8%E5%8C%96/pagetest/%E6%B3%A8%E5%86%8CA.html")

time.sleep(1)

driver.find_element(By.CSS_SELECTOR,"#alerta").click()

alert = driver.switch_to.alert
print(alert.text)

time.sleep(1)

# 点击确认
alert.accept()

time.sleep(1)

driver.find_element(By.CSS_SELECTOR,"#userA").send_keys("admin")

time.sleep(1)

driver.quit()


