import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://192.168.10.139/")

# 登录
driver.find_element(By.CSS_SELECTOR,".red").click()
time.sleep(1)

# 输入正确账号
driver.find_element(By.CSS_SELECTOR,"#username").send_keys("18871312921")
# 输出错误密码
driver.find_element(By.CSS_SELECTOR,"#password").send_keys("1234567")
# 输入验证码
driver.find_element(By.CSS_SELECTOR,"#verify_code").send_keys("8888")
# 点击登录
driver.find_element(By.CSS_SELECTOR,"[name='sbtbutton']").click()
# 输出弹窗信息
info=driver.find_element(By.CSS_SELECTOR,".layui-layer-content").text
print(info)


time.sleep(3)

# 关闭浏览器
driver.quit()
