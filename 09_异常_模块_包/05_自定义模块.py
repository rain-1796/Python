"""
演示自定义模块
"""
# 这里没有写好的自定义模块。。。

# 导入自定义模块使用
# import my_module1
# from my_module1 import test
# test(1, 2)

# 导入不同模块的同名功能
# 当调用这个同名功能的时候，调用到的是后面导入的模块的功能
# from my_module1 import test
# from my_module2 import test
# test(1, 2)

# __main__变量
# from my_module1 import test

# 只在当前文件中调用该函数，其他导入的文件内不符合该条件，则不执行test函数调用
if __name__ == '__main__':
    test (1, 1)


# __all__变量
# 如果一个模块文件中有`__all__`变量，当使用`from xxx import *`导入时，只能导入这个列表中的元素
from my_module1 import *
test_a(1, 2)
# test_b(2, 1)

