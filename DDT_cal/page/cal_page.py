from selenium.webdriver.common.by import By

from base.base_operat import BashOperat


class CalPage(BashOperat):

    digit_btn=(By.CSS_SELECTOR,"#simple{}")
    add_btn=(By.CSS_SELECTOR,"#simpleAdd")
    eql_btn=(By.CSS_SELECTOR,"#simpleEqual")
    result=(By.CSS_SELECTOR,"#resultIpt")

    # 点击数字
    def click_num(self,num):
        return self.find_el_num(self.digit_btn,num)

    # 点击加号
    def click_add(self):
        return self.click(self.add_btn)

    # 点击等于
    def click_eql(self):
        return self.click(self.eql_btn)

    # 查看结果
    def get_res(self):
        return self.find_el(self.result).get_attribute("value")