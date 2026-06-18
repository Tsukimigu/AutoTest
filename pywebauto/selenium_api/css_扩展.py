# 导包
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
       
# 创建驱动对象（打开浏览器）
driver = webdriver.Chrome()
# 业务操作
driver.get("file:///D:/app/%E7%99%BE%E5%BA%A6%E7%BD%91%E7%9B%98/download/1-%E5%9F%BA%E7%A1%80%E5%85%A5%E9%97%A8%E8%AF%BE%E4%BB%B6/9-UI%E8%87%AA%E5%8A%A8%E5%8C%96/pagetest/%E6%B3%A8%E5%86%8CA.html")

time.sleep(3)
# driver.find_element(By.CSS_SELECTOR,"input[type^='t']").send_keys("admin")    #开头
# driver.find_element(By.CSS_SELECTOR,"input[type*='ex']").send_keys("admin")     #包含
driver.find_element(By.CSS_SELECTOR,"input[type$='t']").send_keys("admin")      #结尾

# 暂停3秒
time.sleep(3)

# 关闭驱动对象（关闭浏览器）
driver.quit()


