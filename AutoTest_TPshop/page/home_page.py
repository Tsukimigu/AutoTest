from selenium.webdriver.common.by import By

from base.base_operat import BashOperat


class HomePage(BashOperat):

    # 待付款连接
    to_be_pay_link=By.XPATH,"//*[text()='待付款']"
    # 支付按钮
    pay_btn=By.CSS_SELECTOR,".ps_lj"


    def click_to_be_pay(self):
        return self.click(self.to_be_pay_link)

    def click_pay_btn(self):
        return self.click(self.pay_btn)