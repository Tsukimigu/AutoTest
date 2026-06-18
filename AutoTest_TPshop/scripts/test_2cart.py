import time

import pytest

from page.goods_detail_page import GoodsDetailPage
from page.goods_search_page import GoodsSearchPage
from page.login_page import LoginPage
from utiles.DriverUtils import DriverUtils
from page.index_page import IndexPage
from utiles.analyse_data import analyse_data

class TestCart():

    def setup_method(self):
        # 创建驱动
        self.driver=DriverUtils.get_driver()

        # 设置浏览器不关闭
        DriverUtils.set_switch(True)

        # 使用驱动操作首页和登录页面
        # page页面都是继承base中的操作类，并且page中没有操作driver的方法，所以实际上driver是交给base进行管理
        self.index_page=IndexPage(self.driver)
        self.goods_search_page=GoodsSearchPage(self.driver)
        self.goods_detail_page=GoodsDetailPage(self.driver)

        # 驱动获取地址
        self.driver.get("http://192.168.10.139/")

        self.driver.add_cookie({"name": "uname", "value":"18871312921"})
        self.driver.refresh()

    def teardown_module(self):
        time.sleep(1)
        DriverUtils.quit_driver()


    def test_cart(self):
        time.sleep(3)
        self.index_page.input_search("小米手机5")
        self.index_page.click_search()
        self.goods_search_page.click_cart_btn()
        self.goods_detail_page.click_join_cart()

        time.sleep(1)

        assert "添加成功" == self.goods_detail_page.get_alt_info()

