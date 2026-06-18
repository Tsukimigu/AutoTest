from selenium.webdriver.common.by import By

from base.base_operat import BashOperat

class OrderPayPage(BashOperat):
    # 订单信息
    order_info=By.CSS_SELECTOR,".erhuh h3"

    # 付款方式(货到付款)
    arrived_pay=By.CSS_SELECTOR,"[value='pay_code=cod']"

    # 确认支付方式按钮
    pay_btn=By.CSS_SELECTOR,".order-payment-action-area>a"

    #获取订单信息
    def get_order_info(self):
        return self.find_el(self.order_info).text

    # 点击货到付款
    def click_arrivec_pay(self):
        return  self.click(self.arrived_pay)

    #点击确认支付
    def click_pay_btn(self):
        return  self.click(self.pay_btn)