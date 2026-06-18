import logging

import allure
import jsonpath

from utils.send_request import send_sql_request


def json_extractor(case,res,all):
    # json提取
    if case["jsonExData"]:
        with allure.step("4,json提取"):
            for key, value in eval(case["jsonExData"]).items():
                # print(key)
                # print(value)

                value = jsonpath.jsonpath(res.json(), value)[0]
                all[key] = value

                # print(all)
            logging.info(f'4.json提取，根据{case["jsonExData"]}提取数据，此时全局变量中存放的数据为：{all}')


def jdbc_extractor(case,all):
    # 数据库提取
    if case["sqlExData"]:
        with allure.step("4,数据库提取"):
            # key提取到的数据的键值，value:提取数据需要用到sql语句
            for key, value in eval(case["sqlExData"]).items():
                # print(key)
                # print(value)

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
                # cur.execute(value)
                # result = cur.fetchone()
                # value = result[0]
                # # print(value)
                # cur.close()
                # conn.close()

                value = send_sql_request(value)

                all[key] = value
                # print(all)
            logging.info(f'4.jdbc提取，根据{case["sqlExData"]}提取数据，此时全局变量中存放的数据为：{all}')