from selenium.webdriver.common.by import By

from v6.base.base_operat import BashOperat


class LoginPage(BashOperat):

    login_link_element = (By.CSS_SELECTOR, ".red")
    login_username_element = (By.CSS_SELECTOR, "#username")
    login_password_element = (By.CSS_SELECTOR, "#password")
    login_verify_element = (By.CSS_SELECTOR, "#verify_code")
    login_button_element = (By.CSS_SELECTOR, "[name='sbtbutton']")
    login_alter_element = (By.CSS_SELECTOR, ".layui-layer-content")

    # 点击主页面登录
    def click_login_link(self):
        return self.click(self.login_link_element)
        # return self.find_el(self.login_link_element).click()

    # 输入账号
    def input_username(self,content):
        return self.input(self.login_username_element,content)
        # return  self.find_el(self.login_username_element).send_keys(username)

    # 输出密码
    def input_password(self,content):
        return self.input(self.login_password_element,content)
        # return self.find_el(self.login_password_element).send_keys(password)

    # 输入验证码
    def input_verify_code(self,content):
        return self.input(self.login_verify_element,content)
        # return self.find_el(self.login_verify_element).send_keys(code)

    # 点击登录按钮
    def click_login_button(self):
        return self.click(self.login_button_element)
        # return self.find_el(self.login_button_element).click()

    # 输出弹窗信息
    def get_info(self):
        return self.find_el(self.login_alter_element).text
        # info = self.driver.find_element(By.CSS_SELECTOR, ".layui-layer-content").text
        # return  info