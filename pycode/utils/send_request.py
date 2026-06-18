import os

import allure
import pymysql
import requests
import logging

from config.config import DB_HOST,DB_PORT,DB_NAME,DB_USER,DB_PWD

@allure.step("2:发送http请求")
# 对请求方式的再次封装成函数，@allure.step对于函数来使用
def send_http_request(**request_data):
    res = requests.request(**request_data)  # 登录响应内容
    # print(res.json())                     #json（）返回字典类型，text（）返回文本类型
    logging.info(f"2.发送http请求，请求数据为：{res.text}")
    return res

def send_sql_request(sql,index=0):
    conn = pymysql.connect(
        # host=DB_HOST,
        # port=DB_PORT,
        # database=DB_NAME,
        # user=DB_USER,
        # password=DB_PWD,
        **eval(os.environ['DB']),
        charset="utf8",
        autocommit="True"  # 自动提交
    )

    cur = conn.cursor()
    cur.execute(sql)
    result = cur.fetchone()
    cur.close()
    conn.close()

    return result[index]

