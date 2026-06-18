import pytest
from demo import demo

class TestDemo:
#
#     def test_1(self):
#         print(1)
#         assert demo(1)=="你好1"
#
#     def test_2(self):
#         assert demo(2)=="你好2"
#
#     def test_3(self):
#         assert demo(3)=="你好3"

    # @pytest.mark.parametrize("data",[[1,"你好1"],[2,"你好2"],[3,"你好3"]])
    # def test_x(self,data):
    #     print(data,data[0],data[1])
    #     assert demo(data[0])==data[1]

    ll = [
        {"in":1,"out":"你好1"},
        {"in":2,"out":"你好2"},
        {"in":3,"out":"你好3"}
    ]

    @pytest.mark.parametrize("data",ll)
    def test_x(self,data):
        print(data,data["in"],data["out"])
        assert demo(data["in"])==data["out"]