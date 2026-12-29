# Наследование
class Hero:
    """Родительский класс"""
    # Конструктор класса
    def __init__(self, name="John Doe", lvl=1, hp=100):
        # Атрибуты экземпляра класса
        self.name = name
        self.lvl = lvl
        self.hp = hp

    # Методы класса
    def base_action(self):
        return f"{self.name} Base action"

    def cast_spell(self):
        return f"Fire bool"

class MageHero(Hero):
    """Дочерний класс Hero"""
    def __init__(self, name, lvl, hp, mp):
        # Атрибуты экземпляра класса
        super().__init__(name, lvl, hp)
        self.mp = mp
    def  rest(self):
        self.hp += 1
        return f"{self.name} hp +1"
    def cast_spell(self):
        print(f"{self.name} mage spell")


asta = MageHero("Asta", 100, 1000, 100)
kirito = Hero("kirito", 100, 11222)

# print(kirito.cast_spell())
# asta.cast_spell()
# print(asta.rest())
# print(asta.name)
# print(asta.base_action())
# print(asta.rest())
# print(kirito.rest())
class Fly:
    def action(self):
        print("Fly")
class Swim:
    """Swim"""
    # def action(self):
    #     print("Swim")

class Animal(Fly, Swim):
    """Дочерний класс на основе Fly, Swim"""
    # def action(self):
    #     print("Action")

# print(Animal.mro())
# donald_duck = Animal()
# donald_duck.action()
# donald_duck.fly()

class A:
    def action(self):
        print("A")
class B(A):
    def action(self):
        super().action()
        print("B")
class C(A):
    def action(self):
        super().action()
        print("C")
class D(B,C):
    def action(self):
        super().action()
        print("D")

    # print(D.mro())
    # test_obj = D()
    # test_obj.action()
