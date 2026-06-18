from selenium.webdriver.common.by import By

from base.base_operat import BashOperat

class GoodsDetailPage(BashOperat):

    #加入购物车按钮
    join_cart_btn=By.ID,"join_cart"
    #点击加入购物车之后会有弹窗，转换frame
    cart_alt_frame=By.CSS_SELECTOR,"[id*=layui-layer-iframe]"
    #提示信息
    result = By.CSS_SELECTOR,".conect-title>span"

    # 详情页点击加入购物车
    def click_join_cart(self):
        return self.click(self.join_cart_btn)

    #获取弹出框结果
    def get_alt_info(self):
        self.switch_to_frame(self.cart_alt_frame)               #切换frame
        # 获取弹窗提示信息
        return self.find_el(self.result).text