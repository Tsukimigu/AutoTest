import pytest

from demo import demo

class TestDemo:

    @pytest.mark.MY
    def test_1(self):
        assert demo(1)=="你好1"

    @pytest.mark.MY
    def test_2(self):
        assert demo(2)=="你好2"

    @pytest.mark.MY
    @pytest.mark.HG
    def test_3(self):
        assert demo(3)=="你好3"

    @pytest.mark.HG
    def test_4(self):
        assert "hello" in "hello,world"

    @pytest.mark.HG
    def test_5(self):
        assert True