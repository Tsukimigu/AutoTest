import  time

def time_delay(func):
    def inner():
        time.sleep(3)
        res = func()
        return  res                 #返回传入函数调用内部函数参数的结果
    return inner                    #返回内部函数名

def repeat(n):
    def outer(func):
        def inner():
            for i in range(n):
                res = func()
            return  res
        return inner
    return outer


# @time_delay
@repeat(3)
def print123():
    print(123)

print123()

