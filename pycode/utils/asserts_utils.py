import allure
import jsonpath
import logging

from utils.send_request import send_sql_request

# 放在外边会先产生报告模块，不会判断实际有没有该操作的数据
@allure.step("3,http断言")                #会将数据提取出来
def http_assert(case,res):             #case是字典，res是http请求响应结果
    # if case["check"]:
    #     # res.json()返回的是字典，jsonpath.jasonpath()返回的是列表
    #     result = jsonpath.jsonpath(res.json(), case["check"])[0]
    #     logging.info(f"3.http响应断言内容：实际结果({result}) == 预期结果({case["expected"]})")
    #     assert result == case["expected"]
    # else:
    #     logging.info(f"3.http响应断言内容：预期结果({case["expected"]}) in 实际结果({res.text })")
    #     assert case["expected"] in res.text  # case["expected"]:expected->key,case["expected"]->value()字符串

    # 多重断言
    expected = eval(case["expected"])
    if case["check"]:

        # print(1111111111)
        # print(type(case["check"]))
        # print(type(case["expected"]))

        check = eval(case["check"])
        #
        # print(2222222222)
        # print(type(check))
        # print(type(expected))

        for check_key,expected_value in zip(check,expected):
            result = jsonpath.jsonpath(res.json(),f"$..{check_key}")[0]
            logging.info(f"3.http响应断言内容：实际结果({result}) == 预期结果({expected_value})")
            assert result == expected_value
    else:
        for expected_value in expected:
            logging.info(f"3.http响应断言内容：预期结果({expected_value}) in 实际结果({res.text})")
            assert str(expected_value) in res.text  # case["expected"]:expected->key,case["expected"]->value()字符串


def jdbc_assert(case):
    if case["sql_check"] and case["sql_expected"]:
        # conn = pymysql.connect(
        #     host="192.168.10.131",
        #     port=3306,
        #     database="mydb",
        #     user="root",
        #     password="123456",
        #     charset="utf8",
        #     autocommit="True"  # 自动提交
        # )
        #
        # cur = conn.cursor()
        # cur.execute(case["sql_check"])
        # result = cur.fetchone()
        # cur.close()
        # conn.close()

        # print(type(result))

        # 将上面的数据库请求操作封装到send_sql_request函数中
        # 放在里面，先判断该提取数据是否存在，若不存在，则不产生该模块的报告。因为数据库请求不是每个步骤都有
        with allure.step("3,数据库断言"):
            result = send_sql_request(case["sql_check"])
            logging.info(f"3.jdbc响应断言内容：实际结果({result}) == 预期结果({case['sql_expected']})")
            assert result == case["sql_expected"]