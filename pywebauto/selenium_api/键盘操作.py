import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("file:///D:/app/%E7%99%BE%E5%BA%A6%E7%BD%91%E7%9B%98/download/1-%E5%9F%BA%E7%A1%80%E5%85%A5%E9%97%A8%E8%AF%BE%E4%BB%B6/9-UI%E8%87%AA%E5%8A%A8%E5%8C%96/pagetest/%E6%B3%A8%E5%86%8CA.html")

time.sleep(1)
# 定位需要单击的元素
element=driver.find_element(By.CSS_SELECTOR,"#userA")
element.send_keys("admin1")
time.sleep(1)

# 删除1
element.send_keys(Keys.BACK_SPACE)
time.sleep(1)

# 全选复制
element.send_keys(Keys.CONTROL,"a")
element.send_keys(Keys.CONTROL,"c")

# 粘贴
driver.find_element(By.CSS_SELECTOR,"[name='telA']").send_keys(Keys.CONTROL,"v")

time.sleep(1)

driver.quit()


