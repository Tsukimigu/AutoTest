import time

import pytest

from page.cart_page import CartPage
from page.goods_detail_page import GoodsDetailPage
from page.goods_search_page import GoodsSearchPage
from page.home_page import HomePage
from page.login_page import LoginPage
from page.order_page import OrderPage
from page.order_pay_page import OrderPayPage
from utiles.DriverUtils import DriverUtils
from page.index_page import IndexPage
from utiles.analyse_data import analyse_data

class TestOrder():

    def setup_method(self):
        # 创建驱动
        self.driver=DriverUtils.get_driver()

        # 设置浏览器不关闭
        DriverUtils.set_switch(True)

        # 使用驱动操作首页和登录页面
        # page页面都是继承base中的操作类，并且page中没有操作driver的方法，所以实际上driver是交给base进行管理
        self.index_page=IndexPage(self.driver)
        self.login_page = LoginPage(self.driver)
        self.goods_search_page=GoodsSearchPage(self.driver)
        self.goods_detail_page=GoodsDetailPage(self.driver)
        self.cart_page=CartPage(self.driver)
        self.order_page=OrderPage(self.driver)
        self.order_pay_page=OrderPayPage(self.driver)
        self.home_page=HomePage(self.driver)

        # 驱动获取地址
        self.driver.get("http://192.168.10.139/")
        self.driver.add_cookie({"name": "uname", "value":"18871312921"})
        self.driver.refresh()

        time.sleep(3)

        # self.index_page.click_login()
        # self.login_page.input_username("18871312921")
        # self.login_page.input_password("123456")
        # self.login_page.input_verify_code("8888")
        # self.login_page.click_login_button()

    # 这里可以尝试使用module模块清除，而不是每个方法都清除
    def teardown_module(self):
        time.sleep(1)
        DriverUtils.quit_driver()

    def test_submit_order(self):
        self.driver.back()

        time.sleep(2)

        self.index_page.click_mycart()
        self.cart_page.click_to_pay()
        time.sleep(3)
        self.order_page.click_submit()
        time.sleep(3)

        assert "订单提交成功，请您尽快付款" in self.order_pay_page.get_order_info()

    def test_pay(self):
        # # 驱动获取地址
        # self.driver.add_cookie({"name": "uname", "value": "18871312921"})
        # self.driver.refresh()

        time.sleep(2)

        self.index_page.click_myorder()
        # 切换窗口
        self.index_page.switch_to_window()
        time.sleep(1)
        self.home_page.click_to_be_pay()
        self.home_page.click_pay_btn()
        # 切换窗口
        self.home_page.switch_to_window()
        self.order_pay_page.click_arrivec_pay()
        self.order_pay_page.click_pay_btn()
        time.sleep(3)

        assert "订单提交成功，我们将在第一时间给你发货" in self.order_pay_page.get_order_info()