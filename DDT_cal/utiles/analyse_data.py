import json


def analyse_data(filename):
    with open("../data/"+filename,"r",encoding="utf-8")as f:
        data_list=[]
        dict_data=json.load(f)
        for value in dict_data.values():
            data_list.append(value)
        return data_list

    # print(type(data_list[0]),data_list[0]["data"][0])

# analyse_data("cal_data.json")
