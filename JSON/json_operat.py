import json

str1 ={
    "name":"张三",
    "age":23,
    "isman":True,
    "address":None
}
print(type(str1))

#将字典转换成json字符串
str2 =json.dumps(str1)
print(str2,type(str2))

# 再将json字符串装换成字典
str3 =json.loads(str2)
print(str3,type(str3))



