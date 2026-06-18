import requests

# 查询全部区域信息
# response = requests.get("http://192.168.10.131:1234/area/listarea")

# 查询单个区域信息
# response = requests.get("http://192.168.10.131:1234/area/getareabyid?areaId=1")
#response = requests.get("http://192.168.10.131:1234/area/getareabyid",params={"areaId": 1})

# 新增一个区域信息
# response = requests.post("http://192.168.10.131:1234/area/addarea",data={"areaName":"中发白","priority":"700"})

# 修改一个区域信息
# response = requests.put("http://192.168.10.131:1234/area/modifyarea",json={"areaId": 5,"areaName":"中发白123","priority":"800"})

# 删除一个区域信息
response = requests.delete("http://192.168.10.131:1234/area/removearea",params={"areaId": 5})

# 打印结果d
print("状态码：",response.status_code)                     #返回结果是一个类
print("响应体（文本）：",response.text)

