from demo import demo

class TestDemo:

    def test_1(self):               #使用方法一，传参
        print(1)
        assert demo(1)=="你好1"

    def test_2(self):
        assert demo(2)=="你好2"

    # @pytest.mark.usefixtures("f")
    def test_3(self):
        assert demo(3)=="你好3"
