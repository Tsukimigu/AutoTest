from demo import demo


class TestDemo:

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