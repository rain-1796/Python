"""
演示Python for循环临时变量的作用域
"""
i = 0 # 提前在循环之外定义变量
for i in range(5):
    print(i)

print(i)

