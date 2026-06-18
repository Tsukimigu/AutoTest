import logging
import sys

import pytest
import os
from utils.send_feishu_msg import send_feishu_msg

# if __name__ =="__main__":
# __name__内置变量，运行环境检测，当直接运行本程序时__name__==__main__
# 当本程序通过其他程序导入包启动，则__name__！=__main__

# --alluredir 中间结果路径
# --clean-alluredir每次运行清楚中间结果

# os.system（）相当于在命令行输入命令

# allure generate 中间结果 -o 最后报告 --clean

if __name__ =="__main__":

    # print(sys.argv)

    if len(sys.argv)==2:
        if sys.argv[1]=="test":
            # 测试环境
            # 下面的参数在实际测试环境中和生产环境不相同，暂时就用该参数
            os.environ["URL"] = "http://192.168.10.142/api/cloud-api"
            os.environ["DB"] = str({
                "host": "192.168.10.142",
                "port": 3306,
                "database": "xingyun",
                "user": "root",
                "password": "123456"
            })
            os.environ["EVN"]="test"

        elif sys.argv[1]=="prod":
            # 生产环境
            os.environ["URL"]="http://192.168.10.142/api/cloud-api"
            os.environ["DB"]=str({
                "host":"192.168.10.142",
                "port":3306,
                "database":"xingyun",
                "user":"root",
                "password":"123456"
            })
            os.environ["EVN"] = "prod"
    else:
        logging.error("请输入正常的命令：python run.py test或者 python run.py prod")



    pytest.main(["-vs","./testcases/test_runner.py","--alluredir","./report/json_report","--clean-alluredir"])
    os.system("allure generate ./report/json_report -o ./report/html_report --clean")

    from utils.send_feishu_msg import send_feishu_msg
    # 发送信息报告
    send_feishu_msg()