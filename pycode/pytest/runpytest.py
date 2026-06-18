import pytest

# if __name__ =="__main__":
# __name__内置变量，运行环境检测，当直接运行本程序时__name__==__main__
# 当本程序通过其他程序导入包启动，则__name__！=__main__

if __name__ =="__main__":
    pytest.main(["-vs","datatoparams.py"])