"""
演示设计模式之工厂模式
"""
# 当需要大量创建一个类的实例的时候， 可以使用工厂模式。
# 大批量创建对象的时候有统一的入口，易于代码维护。

class Person:
    pass

class Worker(Person):
    pass

class Student(Person):
    pass

class Teacher(Person):
    pass


# 符合条件时，返回对应类的构造函数
class PersonFactory:
    def get_person(self, p_type):
        if p_type == 'w':
            return Worker()
        elif p_type == 's':
            return Student()
        else:
            return Teacher()


pf = PersonFactory()
worker = pf.get_person('w')
stu = pf.get_person('s')
teacher = pf.get_person('t')

