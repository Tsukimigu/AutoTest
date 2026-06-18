import logging
import os

import allure

from config.config import BASE_URL
from utils.ocr_utils import get_sn_captcha

@allure.step("1.解析数据")
def analyse_utils(case):
    # 解析数据
    # 将excel中读取的数据列表中的每个数据字典进行数据处理
    # data外层数据是列表，case是字典，case[]读取的是字符串，部分数据传参是需要字典
    method = case["method"]
    url = os.environ['URL'] + case["path"]
    headers = eval(case["headers"]) if isinstance(case["headers"], str) else None
    params = eval(case["params"]) if isinstance(case["params"], str) else None
    data = eval(case["data"]) if isinstance(case["data"], str) else None
    json = eval(case["json"]) if isinstance(case["json"], str) else None
    # 文件上传case["files"] = {"files":(元素1，元素2，元素3)}
    # 元素1：文件名，元素2：open（），元素3：文件格式
    files = eval(case["files"]) if isinstance(case["files"], str) else None

    # if isinstance(case["headers"],str):
    #     eval(case["headers"])
    # else:
    #     case["headers"]=None

    request_data = {
        "method": method,
        "url": url,
        "headers": headers,
        "params": params,
        "data": data,
        "json": json,
        "files": files
    }

    logging.info(f"1.解析请求数据,请求数据为：{request_data}")
    return request_data