"""
演示Python pymysql库的基础操作
"""
from pymysql import Connection

# 构建到MySQL数据库的链接
conn = Connection(
    host="localhost",   # 主机名（IP）
    port=3306,          # 端口
    user="root",        # 账户
    password="123456",  # 密码
    autocommit=True     # 设置自动提交
)

# 打印Mysql数据库软件信息
# print(conn.get_server_info())

# 创建游标
cursor = conn.cursor()

# 当数据库 PyMysql 不存在时：正常创建新数据库
# 当数据库 PyMysql 已存在时：静默跳过，不会报错，也不会重复创建

# 执行创建数据库的SQL（例如创建名为'PyMysql'的数据库）
db_name = "PyMysql"  # 替换为你想要的数据库名
cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")

# 验证是否创建成功
cursor.execute("SHOW DATABASES")
print("现有数据库：", cursor.fetchall())  # 查看所有数据库

# 选中数据库
conn.select_db("PyMysql")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS student(
        no INT,
        name VARCHAR(32),
        age INT,
        sex CHAR(1)
    )
""")

# 关闭连接
cursor.close()
conn.close()


