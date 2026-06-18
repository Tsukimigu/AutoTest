from demo import demo

def setup_module():                                 #模块级别的，测试模块前调用一次，一个模块可以包含多个类
    print("setup_module")

class TestDemo:

    def setup_method(self):                         #方法级别的，每个方法测试前都调用一次
        print("setup_method")

    def setup_class(self):                          #类级别的，写在测试类中，测试类调用前调用一次
        print("setup_class")

    def test_1(self):
        assert demo(1)=="你好1"

    def test_2(self):
        assert demo(2)=="你好2"

    def test_3(self):
        assert demo(3)=="你好3"

    def test_4(self):
        assert "hello" in "hello,world"

    def test_5(self):
        assert True