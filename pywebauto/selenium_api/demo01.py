# 导包
import time

from  selenium import webdriver

# 创建驱动对象（打开浏览器）
driver = webdriver.Chrome()

# 打开百度首页
driver.get("http://www.baidu.com")

# 暂停3秒
time.sleep(3)

# 关闭驱动对象（关闭浏览器）
driver.quit()