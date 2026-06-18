import pytest

from demo import demo


class TestDemo:

    # def teardown_class(self):
    #     assert False                    #模拟测试报告error错误（测试用例以外的断言错误）

    @pytest.mark.skip                   #模拟测试报告的跳过测试用例skipif(判断，备注)
    def test_1(self):
        assert demo(1)=="你好1"

    def test_2(self):
        assert demo(2)=="你好2"

    def test_3(self):
        assert demo(3)=="你好3"

    def test_4(self):
        assert "hello" in "hello,world"

    def test_5(self):
        assert False                #模拟测试报告断言错误

    @pytest.mark.xfail
    def test_6(self):
        assert False                #预期失败，真实失败——>成功

    @pytest.mark.xfail
    def test_7(self):               #预期失败，真是成功——>失败
        assert 2>1

    # @pytest.mark.flaky(reruns=3,reruns_delay=3)
    def test_8(self):
        assert False