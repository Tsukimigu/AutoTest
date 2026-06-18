import time

from selenium.webdriver.common.by import By
from v3.DriverUtiles import DriverUtiles
from v4.page.login_page import LoginPage


class Test_login:
    def setup_method(self):
        self.driver = DriverUtiles.get_driver()

        self.login_page =LoginPage(self.driver)             # 打开页面前初始化driver

        self.driver.get("http://192.168.10.139/")

    def teardown_method(self):
        DriverUtiles.quit_dirver()



    def test_account_not_exits(self):
        # 登录
        self.login_page.click_login_link()
        # self.driver.find_element(By.CSS_SELECTOR, ".red").click()
        time.sleep(1)

        # 输入账号
        self.login_page.input_username("18600000000")
        # self.driver.find_element(By.CSS_SELECTOR, "#username").send_keys("18600000000")

        # 输出密码
        self.login_page.input_password("123456")
        # self.driver.find_element(By.CSS_SELECTOR, "#password").send_keys("123456")

        # 输入验证码
        self.login_page.input_verify_code("8888")
        # self.driver.find_element(By.CSS_SELECTOR, "#verify_code").send_keys("8888")

        # 点击登录
        self.login_page.click_login_button()
        # self.driver.find_element(By.CSS_SELECTOR, "[name='sbtbutton']").click()

        # # 输出弹窗信息
        # info = self.driver.find_element(By.CSS_SELECTOR, ".layui-layer-content").text

        assert "账号不存在!"==self.login_page.get_info()

    def test_password_error(self):
        # 登录
        self.login_page.click_login_link()
        # self.driver.find_element(By.CSS_SELECTOR, ".red").click()
        time.sleep(1)

        # 输入正确账号
        self.login_page.input_username("18871312921")
        # self.driver.find_element(By.CSS_SELECTOR, "#username").send_keys("18871312921")

        # 输出错误密码
        self.login_page.input_password("1234567")
        # self.driver.find_element(By.CSS_SELECTOR, "#password").send_keys("1234567")

        # 输入验证码
        self.login_page.input_verify_code("8888")
        # self.driver.find_element(By.CSS_SELECTOR, "#verify_code").send_keys("8888")

        # 点击登录
        self.login_page.click_login_button()
        # self.driver.find_element(By.CSS_SELECTOR, "[name='sbtbutton']").click()

        # 输出弹窗信息
        # info = self.driver.find_element(By.CSS_SELECTOR, ".layui-layer-content").text

        assert "密码错误!"==self.login_page.get_info()