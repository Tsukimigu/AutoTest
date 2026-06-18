import time

import pytest

from page.login_page import LoginPage
from utiles.DriverUtiles import DriverUtiles
from utiles.analyse_data import analyse_data


class Test_login:
    def setup_method(self):
        self.driver = DriverUtiles.get_driver()

        self.login_page =LoginPage(self.driver)             # 打开页面前初始化driver

        self.driver.get("http://192.168.10.139/")

    def teardown_method(self):
        DriverUtiles.quit_dirver()

    @pytest.mark.parametrize("params",analyse_data("login_data.json"))
    def test_login(self,params):
        # 登录
        self.login_page.click_login_link()
        time.sleep(1)

        # 输入账号
        self.login_page.input_username(params["username"])

        # 输出密码
        self.login_page.input_password(params["password"])

        # 输入验证码
        self.login_page.input_verify_code(params["verify_code"])

        # 点击登录
        self.login_page.click_login_button()

        # # 输出弹窗信息
        assert params["info"] == self.login_page.get_info()

