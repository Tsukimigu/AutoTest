from selenium.webdriver.common.by import By

from base.base_operat import BashOperat


class IndexPage(BashOperat):

    # 登录连接
    login_link_btn=By.CLASS_NAME,"red"
    # 搜索输入框
    search_input=By.ID,"q"
    # 搜索按钮
    search_btn=By.CLASS_NAME,"ecsc-search-button"
    # 我的订单连接
    myorder_link=By.CSS_SELECTOR,"ul[class='top-ri-header fr clearfix']>li>a"
    # 我的购物车按钮
    mycart_link=By.CSS_SELECTOR,"div[class='c-n fl']>span"

    # 点击登录连接
    def click_login(self):
        return self.click(self.login_link_btn)

    # 输入搜索信息
    def input_search(self,content):
        return self.input(self.search_input,content)

    # 点击搜索按钮
    def click_search(self):
        return self.click(self.search_btn)

    # 点击我的订单
    def click_myorder(self):
        return self.click(self.myorder_link)

    # 点击我的购物车
    def click_mycart(self):
        return self.click(self.mycart_link)