from selenium.webdriver.common.by import By

from base.base_operat import BashOperat

class OrderPage(BashOperat):
    # 提交按钮
    submit_btn=By.CSS_SELECTOR,".Sub-orders>span"

    # 点击提交按钮
    def click_submit(self):
        return self.click(self.submit_btn)