from selenium.webdriver.common.by import By

from base.base_operat import BashOperat

class CartPage(BashOperat):
    # 结算按钮
    to_pay_btn=By.CLASS_NAME,"gwc-qjs"

    # 点击结算按钮
    def click_to_pay(self):
        return self.click(self.to_pay_btn)