from selenium.webdriver.common.by import By

from base.base_operat import BashOperat

class GoodsSearchPage(BashOperat):

    # 加入购物车按钮(跳转到详情页)
    cart_btn=By.CSS_SELECTOR,".p-btn>a"

    # 点击加入购物车按钮
    def click_cart_btn(self):
        return self.click(self.cart_btn)