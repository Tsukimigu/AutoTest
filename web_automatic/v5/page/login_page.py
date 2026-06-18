from selenium.webdriver.common.by import By


class LoginPage:

    login_link_element = (By.CSS_SELECTOR, ".red")
    login_username_element = (By.CSS_SELECTOR, "#username")
    login_password_element = (By.CSS_SELECTOR, "#password")
    login_verify_element = (By.CSS_SELECTOR, "#verify_code")
    login_button_element = (By.CSS_SELECTOR, "[name='sbtbutton']")
    login_alter_element = (By.CSS_SELECTOR, ".layui-layer-content")

    def __init__(self,driver):
        self.driver = driver

    def find_el(self,feature):
        return self.driver.find_element(*feature)

    # 点击主页面登录
    def click_login_link(self):
        return self.find_el(self.login_link_element).click()
        # return self.driver.find_element(By.CSS_SELECTOR, ".red").click()

    # 输入不存在（错误）账号
    def input_username(self,username):
        return  self.find_el(self.login_username_element).send_keys(username)
        # return self.driver.find_element(By.CSS_SELECTOR, "#username").send_keys(username)

    # 输出正常密码
    def input_password(self,password):
        return self.find_el(self.login_password_element).send_keys(password)
        # return self.driver.find_element(By.CSS_SELECTOR, "#password").send_keys(password)

    # 输入验证码
    def input_verify_code(self,code):
        return self.find_el(self.login_verify_element).send_keys(code)
        # return self.driver.find_element(By.CSS_SELECTOR, "#verify_code").send_keys(code)

    # 点击登录按钮
    def click_login_button(self):
        return self.find_el(self.login_button_element).click()
        # return self.driver.find_element(By.CSS_SELECTOR, "[name='sbtbutton']").click()

    # 输出弹窗信息
    def get_info(self):
        return self.find_el(self.login_alter_element).text
        # info = self.driver.find_element(By.CSS_SELECTOR, ".layui-layer-content").text
        # return  info