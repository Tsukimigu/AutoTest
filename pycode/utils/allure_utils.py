import allure


def allure_init(case):
    # allure初始化
    # 将excel提出的数据中的模板进行处理后
    allure.dynamic.feature(case["feature"])
    allure.dynamic.story(case["story"])
    allure.dynamic.title(f"ID:{case['id']}--{case['title']}")