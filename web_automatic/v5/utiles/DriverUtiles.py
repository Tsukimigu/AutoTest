import time

from selenium import webdriver

class DriverUtiles:

    __driver = None                         # 私有变量，对外不开放，只能通过函数调用，与类外同名变量区分开

    @classmethod                            #可以通过类目直接调用类方法，类似用于c++仿函数
    def get_driver(cls):
        if cls.__driver is None:
            cls.__driver = webdriver.Chrome()
            cls.__driver.maximize_window()
            cls.__driver.implicitly_wait(10)
        return cls.__driver

    @classmethod
    def quit_dirver(cls):
        if cls.__driver is not  None:
            time.sleep(3)

            # 关闭浏览器
            cls.__driver.quit()
            cls.__driver = None

