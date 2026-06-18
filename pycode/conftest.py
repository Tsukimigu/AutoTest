import os

import pymysql

import pytest

# @pytest.fixture(scope="function",autouse="True")
# def f():
#     print("初始化")
#     yield
#     print("销毁资源")

import pytest
from config.config import DB_PORT, DB_HOST, DB_NAME, DB_USER, DB_PWD, sql1, sql2, sql3


@pytest.fixture(scope="session", autouse="True")
def destory_data():
    yield

    sqls = [sql1, sql2, sql3]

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

    for sql in sqls:
        cur.execute(sql)

    cur.close()
    conn.close()
