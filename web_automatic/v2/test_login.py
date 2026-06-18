import time

from selenium import webdriver
from selenium.webdriver.common.by import By

class Test_login:
    def setup_method(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

        self.driver.get("http://192.168.10.139/")

    def teardown_method(self):
        time.sleep(3)

        # 关闭浏览器
        self.driver.quit()

    def test_account_not_exits(self):
        # 登录
        self.driver.find_element(By.CSS_SELECTOR, ".red").click()
        time.sleep(1)

        # 输入不存在（错误）账号
        self.driver.find_element(By.CSS_SELECTOR, "#username").send_keys("18600000000")
        # 输出正常密码
        self.driver.find_element(By.CSS_SELECTOR, "#password").send_keys("123456")
        # 输入验证码
        self.driver.find_element(By.CSS_SELECTOR, "#verify_code").send_keys("8888")
        # 点击登录
        self.driver.find_element(By.CSS_SELECTOR, "[name='sbtbutton']").click()
        # 输出弹窗信息
        info = self.driver.find_element(By.CSS_SELECTOR, ".layui-layer-content").text

        assert "账号不存在!"==info

    def test_password_erroe(self):
        # 登录
        self.driver.find_element(By.CSS_SELECTOR, ".red").click()
        time.sleep(1)

        # 输入正确账号
        self.driver.find_element(By.CSS_SELECTOR, "#username").send_keys("18871312921")
        # 输出错误密码
        self.driver.find_element(By.CSS_SELECTOR, "#password").send_keys("1234567")
        # 输入验证码
        self.driver.find_element(By.CSS_SELECTOR, "#verify_code").send_keys("8888")
        # 点击登录
        self.driver.find_element(By.CSS_SELECTOR, "[name='sbtbutton']").click()
        # 输出弹窗信息
        info = self.driver.find_element(By.CSS_SELECTOR, ".layui-layer-content").text

        assert "密码错误!"==info