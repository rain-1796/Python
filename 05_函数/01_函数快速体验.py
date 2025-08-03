"""
演示：快速体验函数的开发及应用
"""
# 需求，统计字符串的长度，不使用内置函数len()
def string_length(s):
    count = 0
    for char in s:
        count += 1
    return count

# 测试
text = "Hello, World!"
print(string_length(text))  # 输出: 13


