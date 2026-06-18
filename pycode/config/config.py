import os

# 环境基准地址
BASE_URL="http://192.168.10.142/api/cloud-api"

FILE_PATH="./data/测试用例.xlsx"

SHEET_PAG="Sheet1"

# host="192.168.10.131",
# port=3306,
# database="mydb",
# user="root",
# password="123456",
# charset="utf8",
# autocommit="True"  # 自动提交

DB_HOST="192.168.10.142"
DB_PORT=3306
DB_NAME="xingyun"
DB_USER="root"
DB_PWD="123456"

# mysql资源销毁
sql1 = "SELECT * FROM base_data_product WHERE id = '1865655801549557760'"
sql2 = "SELECT * FROM base_data_product WHERE id = '1865655801549557760'"
sql3 = "SELECT * FROM base_data_product WHERE id = '1865655801549557760'"


# 飞书配置参数
WEBHOOK= "https://open.feishu.cn/open-apis/bot/v2/hook/4dfc0f50-cdc9-48e6-b263-5af8d4231c7b"
PROJECT= "星云ERP项目"
FEISHU_IS_SEND = True

#测试报告地址
if os.environ["EVN"]=="prod":
    REPORT_PATH="http://192.168.10.171:8080/job/interface_auto/8/allure/"
