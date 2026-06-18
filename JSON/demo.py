import json

with open("data.json","r",encoding="utf-8") as f:
    data1 = json.load(f)
    print(data1,type(data1))

data2 = data1
with open("data1.json","w",encoding="utf-8")as f:
    json.dump(data2,f,ensure_ascii=False)