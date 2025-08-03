"""
演示Python内置的各类魔术方法
"""

class Student:
    # 创建对象时自动调用（构造函数）。
    def __init__(self, name, age):
        self.name = name        # 学生姓名
        self.age = age          # 学生年龄

    # __str__魔术方法
    # 当对象被print()或str()调用时。
    def __str__(self):
        return f"Student类对象，name:{self.name}, age:{self.age}"

    # 当对象参与比较运算时自动调用。
    # __lt__魔术方法 less than
    def __lt__(self, other):
        return self.age < other.age

    # __le__魔术方法 less equal
    def __le__(self, other):
        return self.age <= other.age

    # __eq__魔术方法 equal
    def __eq__(self, other):
        return self.age == other.age


stu1 = Student("周杰轮", 31)
stu2 = Student("林俊节", 36)
print(stu1)
print(stu2)
print(stu1 < stu2)




