class BashOperat:
    def __init__(self, driver):
        self.driver = driver

    # 查找元素
    def find_el(self,feature):
        return self.driver.find_element(*feature)

    # 点击操作
    def click(self,feature):
        return self.find_el(feature).click()

    # 输入操作
    def input(self,feature,content):
        return self.find_el(feature).send_keys(content)

    # 清除操作
    def clear(self,feature):
        return self.find_el(feature).clear()

    # 转换到指定弹窗
    def switch_to_frame(self,frame_feature):
        return self.driver.switch_to.frame(self.find_el(frame_feature))

    # 从弹窗恢复到默认
    def switch_to_default(self):
        return self.driver.switch_to.default_content()

    # 切换窗口
    def switch_to_window(self):
        handlers=self.driver.window_handles
        return self.driver.switch_to.window(handlers[-1])