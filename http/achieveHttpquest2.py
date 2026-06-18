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

# 行解析
print("状态码：",response.status_code)                     #返回结果是一个类
print("响应体（文本）：",response.text)

# 头解析
print("headers中的数据：",response.headers)
print("headers中的某项数据：",response.headers.get("Content-Type"))        #通过关键字获取键值
print("headers中的cookies：",response.cookies)        #自定义数据类型

# for name,value in response.cookies.items():
#     print(name,value)

# 体解析
print("以文本方式获取响应结果",response.text)
print(type(response.text))
print("以字典方式获取响应结果",response.json())
print(type(response.json()))
