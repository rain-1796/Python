"""
演示面向对象的多态特性以及抽象类（接口）的使用
"""
# 抽象类：含有抽象方法的类称之为抽象类
# 抽象方法：方法体是空实现的（pass）称之为抽象方法

# 抽象类的作用
# 多用于做顶层设计（设计标准），以便子类做具体实现。
# 也是对子类的一种软性约束，要求子类必须复写（实现）父类的一些方法
# 并配合多态使用，获得不同的工作状态。

class Animal:
    def speak(self):
        pass


class Dog(Animal):
    def speak(self):
        print("汪汪汪")


class Cat(Animal):
    def speak(self):
        print("喵喵喵")


def make_noise(animal: Animal):
    """制造点噪音，需要传入Animal对象"""
    animal.speak()


# 演示多态，使用2个子类对象来调用函数
dog = Dog()
cat = Cat()

make_noise(dog)
make_noise(cat)


# 演示抽象类
class AC:
    def cool_wind(self):
        """制冷"""
        pass

    def hot_wind(self):
        """制热"""
        pass

    def swing_l_r(self):
        """左右摆风"""
        pass

# 子类对父类的方法进行重写
class Midea_AC(AC):
    def cool_wind(self):
        print("美的空调制冷")

    def hot_wind(self):
        print("美的空调制热")

    def swing_l_r(self):
        print("美的空调左右摆风")


class GREE_AC(AC):
    def cool_wind(self):
        print("格力空调制冷")

    def hot_wind(self):
        print("格力空调制热")

    def swing_l_r(self):
        print("格力空调左右摆风")

# AC 是类型注解，表示这个参数应该是 AC 类（或它的子类，如 Midea_AC、GREE_AC）的实例对象。
def make_cool(ac: AC):
    ac.cool_wind()

# 分别实例化对象
midea_ac = Midea_AC()
gree_ac = GREE_AC()

make_cool(midea_ac)
make_cool(gree_ac)
