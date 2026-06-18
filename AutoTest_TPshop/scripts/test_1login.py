import logging
import time

import pytest

from page.login_page import LoginPage
from utiles.DriverUtils import DriverUtils
from page.index_page import IndexPage
from utiles.analyse_data import analyse_data


class TestLogin():

    def setup_method(self):
        # 创建驱动
        self.driver=DriverUtils.get_driver()

        # 设置浏览器不关闭
        DriverUtils.set_switch(True)

        # 使用驱动操作首页和登录页面
        # page页面都是继承base中的操作类，并且page中没有操作driver的方法，所以实际上driver是交给base进行管理
        self.index_page=IndexPage(self.driver)
        self.login_page=LoginPage(self.driver)

        # 驱动获取地址
        self.driver.get("http://192.168.10.139/")

    def teardown_module(self):
        # time.sleep(3)
        DriverUtils.quit_driver()

    @pytest.mark.parametrize("params",analyse_data("login_data.json"))
    def test_login(self,params):
        self.index_page.click_login()
        logging.info(f"login by{params["username"]}-{params["password"]}-{params["verify_code"]}")
        self.login_page.input_username(params["username"])
        self.login_page.input_password(params["password"])
        self.login_page.input_verify_code(params["verify_code"])
        self.login_page.click_login_button()

        time.sleep(3)
        assert params["info"] in self.driver.title