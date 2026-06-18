import json


def analyse_data(filename):
    with open("./data/"+filename,"r",encoding="utf-8")as f:
        data_list=[]
        dict_data=json.load(f)
        # print(dict_data)
        for value in dict_data.values():
            data_list.append(value)
        return data_list

    # print(type(data_list[0]),data_list)

# analyse_data("cookie.json")
