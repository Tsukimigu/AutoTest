# 导入requests
import time

import requests
from config.config import *


def send_feishu_msg():

    # 2.定义webhook地址
    webhook = WEBHOOK

    # 3.构造富文本内容
    # "tag":"text"表示文本内容
    # "tag":"a"表示超文本连接
    # "href":"https://www.baidu.com/" 超链接跳转地址

    msg_data = [
        [
            {
                "tag":"text",
                "text":f"项目名称:{PROJECT}"
            }
        ],
        [
            {
                "tag":"text",
                "text":f"执行时间：{time.strftime('%Y-%m-%d %H:%M:%S')}"
            }

        ],
        [
            {
                "tag":"text",
                "text":"详细信息"
            },
            {
                "tag":"a",
                "text":"查看测试报告",
                "href":REPORT_PATH
            }
        ],
    ]


    # 4.构建最终的信息体
    payload={
        "msg_type":"post",
        "content":{
            "post":{
                "zh_cn":{
                    "title":"自动化测试报告",
                    "content":msg_data
                }
            }
        }
    }

    #用于控制是否发送信息

    if FEISHU_IS_SEND:
        # 5.发送信息
        response= requests.post(WEBHOOK,json=payload)

        return response


if __name__ =="__main__":
    send_feishu_msg()

