import allure
import jsonpath
import pymysql
import pytest
import requests
import logging
import jinja2

from utils.excel_utils import read_excel
from utils.allure_utils import allure_init
from utils.analyse_utils import analyse_utils
from utils.send_request import send_http_request,send_sql_request
from utils.asserts_utils import http_assert,jdbc_assert
from utils.extractor import json_extractor,jdbc_extractor


# 初始化数据
#
# test_data=[
#     {
#         "method": "post",
#         "url": "http://192.168.10.131:8888/api/private/v1/login",
#         "params": None,
#         "data": {"username": "admin","password": "123456"},
#         "json": None,
#         "files": None,
#         "headers": None,
#     },
#     {
#         "method": "get",
#         "url": "http://192.168.10.131:8888/api/private/v1/users",
#         "params": {"pagenum": 1 ,"pagesize": 1},
#         "data": None,
#         "json": None,
#         "files": None,
#         "headers": None,
#     }
# ]


class TestRunner():

    all = {}
    data = read_excel()

    @pytest.mark.flaky(reruns=1)                # 验证码识别失败重试

    # data列表（存放了多行数据），每一行数据都是一个字典，迭代处理case
    @pytest.mark.parametrize("case",data)
    def test_case(self,case):

        all = self.all

        # print(case)


        #jinja2.Template(字符串).render(字典)，将字符串中包含的模板和字典中的key进行比较，将value把模板进行替换，返回字符串
        #第一轮迭代登录接口，已经将响应结果存入all字典中，后面的用例若需要使用，则在请求头中设置token的模板即可
        #后续需要用的数据，必须之前的迭代中提取存放在all中
        case = eval(jinja2.Template(str(case)).render(all))

        # allure初始化
        # 将excel提出的数据中的模板进行处理后
        # allure.dynamic.feature(case["feature"])
        # allure.dynamic.story(case["story"])
        # allure.dynamic.title(f"ID:{case["id"]}--{case["title"]}")
        allure_init(case)

        logging.info(f"0.用例ID:{case['id']} 模块:{case['feature']} 场景:{case['story']} 标题:{case['title']}")


        # # 解析数据
        # # 将excel中读取的数据列表中的每个数据字典进行数据处理
        # #data外层数据是列表，case是字典，case[]读取的是字符串，部分数据传参是需要字典
        # method = case["method"]
        # url = "http://192.168.10.131:8888/api/private/v1"+case["path"]
        # headers =eval(case["headers"]) if isinstance(case["headers"],str) else None
        # params = eval(case["params"]) if isinstance(case["params"], str) else None
        # data = eval(case["data"]) if isinstance(case["data"], str) else None
        # json = eval(case["json"]) if isinstance(case["json"], str) else None
        # # 文件上传case["files"] = {"files":(元素1，元素2，元素3)}
        # # 元素1：文件名，元素2：open（），元素3：文件格式
        # files= eval(case["files"]) if isinstance(case["files"], str) else None
        #
        # # if isinstance(case["headers"],str):
        # #     eval(case["headers"])
        # # else:
        # #     case["headers"]=None
        #
        # request_data = {
        #     "method":method,
        #     "url":url,
        #     "headers":headers,
        #     "params":params,
        #     "data":data,
        #     "json":json,
        #     "files":files
        # }

        request_data = analyse_utils(case)

        res = send_http_request(**request_data)             #登录响应内容
        # print(type(res.json()))

        # assert res.json()["meta"]["msg"]==case["expected"]

        # # http断言
        # if case["check"]:
        #     # print(111)
        #     # res.json()返回的是字典，jsonpath.jasonpath()返回的是列表
        #     assert jsonpath.jsonpath(res.json(),case["check"])[0] == case["expected"]
        # else:
        #     # print(222)
        #     assert case["expected"] in res.text         #case["expected"]:expected->key,case["expected"]->value()字符串
        http_assert(case,res)


        # print(case["sql_check"])
        # print(case["sql_expected"])

        # #数据库断言
        # if case["sql_check"] and case["sql_expected"]:
        #
        #     # conn = pymysql.connect(
        #     #     host="192.168.10.131",
        #     #     port=3306,
        #     #     database="mydb",
        #     #     user="root",
        #     #     password="123456",
        #     #     charset="utf8",
        #     #     autocommit="True"  # 自动提交
        #     # )
        #     #
        #     # cur = conn.cursor()
        #     # cur.execute(case["sql_check"])
        #     # result = cur.fetchone()
        #     # cur.close()
        #     # conn.close()
        #
        #     # print(type(result))
        #
        #     #将上面的数据可以请求操作封装到send_sql_request函数中
        #     assert send_sql_request(case["sql_check"]) == case["sql_expected"]
        jdbc_assert(case)

        # #json提取
        # if case["jsonExData"]:
        #     for key,value in eval(case["jsonExData"]).items():
        #         # print(key)
        #         # print(value)
        #
        #         value = jsonpath.jsonpath(res.json(),value)[0]
        #         all[key]=value
        #
        #         # print(all)
        json_extractor(case,res,all)


        # # 数据库提取
        # if case["sqlExData"]:
        #     # key提取到的数据的键值，value:提取数据需要用到sql语句
        #     for key,value in eval(case["sqlExData"]).items():
        #         # print(key)
        #         # print(value)
        #
        #         # conn = pymysql.connect(
        #         #     host="192.168.10.131",
        #         #     port=3306,
        #         #     database="mydb",
        #         #     user="root",
        #         #     password="123456",
        #         #     charset="utf8",
        #         #     autocommit="True"  # 自动提交
        #         # )
        #         #
        #         # cur = conn.cursor()
        #         # cur.execute(value)
        #         # result = cur.fetchone()
        #         # value = result[0]
        #         # # print(value)
        #         # cur.close()
        #         # conn.close()
        #
        #         value = send_sql_request(value)
        #
        #         all[key]=value
        #         # print(all)
        jdbc_extractor(case,all)
