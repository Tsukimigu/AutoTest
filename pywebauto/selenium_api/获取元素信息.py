import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("file:///D:/app/%E7%99%BE%E5%BA%A6%E7%BD%91%E7%9B%98/download/1-%E5%9F%BA%E7%A1%80%E5%85%A5%E9%97%A8%E8%AF%BE%E4%BB%B6/9-UI%E8%87%AA%E5%8A%A8%E5%8C%96/pagetest/%E6%B3%A8%E5%86%8CA.html")

time.sleep(1)

# 输出输入框大小
print(driver.find_element(By.CSS_SELECTOR, "[name='userA']").size)
# 获取超链接的文本
print(driver.find_element(By.CSS_SELECTOR, "a").text)
# 获取超链接的地址
print(driver.find_element(By.CSS_SELECTOR, "a").get_attribute("href"))
# 判断页面标签span是否可见
print(driver.find_element(By.CSS_SELECTOR, "span").is_displayed())
# 判断取消按钮是否可用
print(driver.find_element(By.CSS_SELECTOR, "[type='reset']").is_enabled())
# 判断是否为可选择状态
print(driver.find_element(By.CSS_SELECTOR, "[value='旅游']").is_selected())


time.sleep(1)

driver.quit()