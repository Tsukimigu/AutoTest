import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.implicitly_wait(10)              #因为新窗口涉及网络，所有需要设计元素等待

driver.get("file:///D:/app/%E7%99%BE%E5%BA%A6%E7%BD%91%E7%9B%98/download/1-%E5%9F%BA%E7%A1%80%E5%85%A5%E9%97%A8%E8%AF%BE%E4%BB%B6/9-UI%E8%87%AA%E5%8A%A8%E5%8C%96/pagetest/%E6%B3%A8%E5%86%8CA.html")

time.sleep(1)
# 保存主页面句柄
print("当前页面句柄是：",driver.current_window_handle)

# 点击产生新窗口，保存句柄
driver.find_element(By.CSS_SELECTOR,"#fw").click()
handles = driver.window_handles
print("所有窗口的句柄是：",handles)

# 切换到新窗口
driver.switch_to.window(handles[1])

driver.find_element(By.CSS_SELECTOR,"input[name='SerchKey']").send_keys("123456")

time.sleep(5)

driver.quit()


