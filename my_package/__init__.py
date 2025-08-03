__all__ = ['my_module1']
# 注意：必须在`__init__.py`文件中添加`__all__ = []`，控制允许导入的模块列表
# 注意:
# __all__针对的是 ’ from ... import * ‘ 这种导入方式
# 对 ‘ import xxx ’ 这种方式无效