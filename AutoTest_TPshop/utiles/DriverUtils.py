import logging
import time

from selenium import webdriver

class DriverUtils:

    __driver = None                         # 私有变量，对外不开放，只能通过函数调用，与类外同名变量区分开
    __switch = False

    @classmethod                            #可以通过类目直接调用类方法，类似用于c++仿函数
    def get_driver(cls):
        if cls.__driver is None:
            logging.info("creat chrom driver")
            cls.__driver = webdriver.Chrome()
            cls.__driver.maximize_window()
            cls.__driver.implicitly_wait(10)
        return cls.__driver

    @classmethod
    def quit_driver(cls):
        if cls.__driver is not None:
            # while cls.__switch is True:
            #     time.sleep(1)
            # 关闭浏览器
            time.sleep(3)
            cls.__driver.quit()
            cls.__driver = None

    @classmethod
    def set_switch(cls,switch):
        cls.__switch = switch

