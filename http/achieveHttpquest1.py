import requests

kw1 = {
    "method": "get",
    "url": "http://192.168.10.131:1234/area/listarea",
    "params": None,
    "data": None,
    "json": None,
    "files": None,
    "headers": None,
}

# 查询全部区域信息
response = requests.request(**kw1)

# 打印结果d
print("状态码：",response.status_code)                     #返回结果是一个类
print("响应体（文本）：",response.text)

