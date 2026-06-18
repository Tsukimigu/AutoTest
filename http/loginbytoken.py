import jsonpath
import requests

# 初始化数据
login = {
    "method": "post",
    "url": "http://192.168.10.131:8888/api/private/v1/login",
    "params": None,
    "data": {"username": "admin","password": "123456"},
    "json": None,
    "files": None,
    "headers": None,
}

user_list = {
    "method": "get",
    "url": "http://192.168.10.131:8888/api/private/v1/users",
    "params": {"pagenum": 1 ,"pagesize": 1},
    "data": None,
    "json": None,
    "files": None,
    "headers": None,
}

# 登录
loginres = requests.request(**login)
#print(loginres.text)                   #文本数据以字符串方式存储，后面提取token时无法像字典一样进行操作
print(loginres.json())

# 提取token
# 方法一
# tokenres = loginres.json()["data"]["token"]
# print(tokenres)

# 方法二
# jsonpath.jsonpath(需要处理的字典数据，jsonpath表达式)
tokenres = jsonpath.jsonpath(loginres.json(),"$..token")[0]


#获取用户列表
#将token放在请求头中传递
user_list["headers"]={"Authorization":tokenres}
getuserlistres = requests.request(**user_list)
print(getuserlistres.json())