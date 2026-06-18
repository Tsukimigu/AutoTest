# # 迭代器
# list=[1,2,3]
#
# iter1 = iter(list)
#
# print(next(iter1))
# print(next(iter1))
# print(next(iter1))
#
# # 生成器
# def gen():
#     for i in range(3):
#         yield i
#
# iter2 = gen()
# print(next(iter2))
# print(next(iter2))
# print(next(iter2))


def gen():
    while True:
        print("1111111")
        yield
        print("22222222")

iter3 = gen()

print(next(iter3))
print(next(iter3))
