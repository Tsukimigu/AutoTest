import time

import pytest

from page.cal_page import CalPage
from utiles.DriverUtiles import DriverUtiles
from utiles.analyse_data import analyse_data


class Test_cal:
    def setup_method(self):
        self.driver = DriverUtiles.get_driver()

        self.cal_page =CalPage(self.driver)             # 打开页面前初始化driver

        self.driver.get("http://cal.apple886.com/")

    def teardown_method(self):
        DriverUtiles.quit_dirver()

    @pytest.mark.parametrize("params",analyse_data("cal_data.json"))
    def test_login(self,params):
        # 点击数字
        for i in params["data"]:
            time.sleep(1)
            self.cal_page.click_num(i)
            # 点击加号
            time.sleep(1)
            self.cal_page.click_add()
        # 点击等于
        time.sleep(1)
        self.cal_page.click_eql()
        # 查看结果
        time.sleep(1)
        assert str(params["result"]) == self.cal_page.get_res()
