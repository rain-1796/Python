"""
演示文件的写入
"""

# 打开文件，不存在的文件, r, w, a
import time

# f = open("D:/test.txt", "w", encoding="UTF-8") # w模式只允许写入，不允许读取。
# write写入
# f.write("Hello World!!!")       # 内容写入到内存中

# # flush刷新
# f.flush()                       # 将内存中积攒的内容，强制立即 写入到硬盘的文件中

# close关闭
# f.close()                       # close方法，内置了flush的功能的


# 打开一个存在的文件
f = open("D:/test.txt", "w", encoding="UTF-8")
# write写入、flush刷新
f.write("黑马程序员") #打开的文件如果内容，会先清空

# close关闭文件时，缓冲区会自动刷新（写入硬盘）
f.close()

# time.sleep(10)
