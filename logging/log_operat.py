import logging
import logging.handlers

# 创建日志器对象
logger = logging.getLogger("mylog")

# 设置级别
logger.setLevel(level=logging.DEBUG)

# 创建处理器
ls=logging.StreamHandler()          #处理日志文件输出位置（控制台）
lf=logging.handlers.TimedRotatingFileHandler("mylog.log","S",backupCount=2)

# 创建格式器
fmt = "%(asctime)s %(levelname)s [%(name)s] [%(filename)s:%(funcName)s:%(lineno)d] - %(message)s"
formatter=logging.Formatter(fmt=fmt)

# 将格式器加入处理器
ls.setFormatter(formatter)
lf.setFormatter(formatter)

# 将处理器加入日志器
logger.addHandler(ls)
logger.addHandler(lf)

while True:
    logger.debug("aaaaaaa")