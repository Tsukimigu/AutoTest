import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("file:///D:/app/%E7%99%BE%E5%BA%A6%E7%BD%91%E7%9B%98/download/1-%E5%9F%BA%E7%A1%80%E5%85%A5%E9%97%A8%E8%AF%BE%E4%BB%B6/9-UI%E8%87%AA%E5%8A%A8%E5%8C%96/pagetest/%E6%B3%A8%E5%86%8CA.html")

time.sleep(3)
# driver.maximize_window()
# driver.set_window_size(300,300)       #窗口大小
# driver.set_window_position(300,300)         #窗口位置
# driver.back()               #后退
# driver.forward()            #前进
# driver.refresh()            #刷新

# print("标题：",driver.title)
# print("当前页面的地址：",driver.current_url)

driver.find_element(By.CSS_SELECTOR,"#fw").click()

# time.sleep(5)
# driver.close()


time.sleep(3)
driver.quit()