from str_tools_py import str_tool


# 都指向同一个对象
s1 = str_tool
s2 = str_tool

print(id(s1))
print(id(s2))