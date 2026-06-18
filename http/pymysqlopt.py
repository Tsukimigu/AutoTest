import pymysql

# 创建连接
conn = pymysql.connect(
    host = "192.168.10.131",
    port = 3306,
    database = "api_test",
    user = "root",
    password = "123456",
    charset = "utf8",
    autocommit = "True"         #自动提交
)

# 创建游标
cur = conn.cursor()

# 核心操作
# 查询数据
sql = "select * from t_area"
cur.execute(sql)

# res1 = cur.fetchone()          #一次只拿一行数,返回元组
# print(res1)
# res2 = cur.fetchone()
# print(res2)

res3 = cur.fetchall()           #拿取全部数据，用元组储存
print(res3)

# 增删改
sql1 = "delete from t_area where area_name = '11111'"
cur.execute(sql1)
# conn.commit()

print(cur.rowcount)

# 关闭游标
cur.close()

#关闭连接
conn.close()