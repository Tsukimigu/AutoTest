import pytest

from demo import demo

class TestDemo:

    @pytest.mark.run(order=10)
    def test_1(self):
        assert demo(1)=="你好1"

    @pytest.mark.run(order=50)
    def test_2(self):
        assert demo(2)=="你好2"

    @pytest.mark.run(order=30)
    def test_3(self):
        assert demo(3)=="你好3"

    @pytest.mark.run(order=20)
    def test_4(self):
        assert "hello" in "hello,world"

    @pytest.mark.run(order=40)
    def test_5(self):
        assert True