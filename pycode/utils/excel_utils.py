import openpyxl

from config.config import FILE_PATH, SHEET_PAG


def read_excel():
    # 打开文件
    workbook = openpyxl.load_workbook(FILE_PATH)

    # 选择表
    worksheet = workbook[SHEET_PAG]

    # 读取数据
    # 数据存放在excel表中，第一行是说明文字，第二行为key，后面的则为value
    # 后续@pytest.mark.parametrize数据通常外层用列表存放，而reque请求需要字典
    data = []
    key = [cell.value for cell in worksheet[2]]
    # print(key)
    for row in worksheet.iter_rows(min_row=3,values_only=True):      #min_row开始的行，values_only指定数据类似cell.value
        # print(row)
        dict_data = dict(zip(key,row))              #zip将key和row中的数据进行绑定，注意循环里面读取到的数据是字符串，后续部分数据需要的是字典
        if dict_data["is_true"]:
            data.append(dict_data)
    # print(type(data),data)

    # 关闭文件
    # workbook.close()

    return data
# read_excel()


