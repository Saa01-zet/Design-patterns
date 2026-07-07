from abc import ABC, abstractmethod

class Sauce(ABC):
    @abstractmethod
    def __str__(self):
        pass


class Filling(ABC):
    @abstractmethod
    def __str__(self):
        pass


class Additive(ABC):
    @abstractmethod
    def __str__(self):
        pass

class TomatoSauce(Sauce):
    def __str__(self):
        return "Томатный соус"

class CreamSauce(Sauce):
    def __str__(self):
        return "Сливочный соус"


class Pesto(Sauce):
    def __str__(self):
        return "Соус Песто"


class MeatFilling(Filling):
    def __str__(self):
        return "Мясная начинка (фарш)"


class SeafoodFilling(Filling):
    def __str__(self):
        return "Морская начинка (креветки)"


class VegetableFilling(Filling):
    def __str__(self):
        return "Овощная начинка (цыпленок и грибы)"


class CheeseFilling(Filling):
    def __str__(self):
        return "Сырная начинка (пармезан)"


class Garlic(Additive):
    def __str__(self):
        return "Чеснок"


class Basil(Additive):
    def __str__(self):
        return "Свежий базилик"


class Chilli(Additive):
    def __str__(self):
        return "Острый перец чили"


class Oregano(Additive):
    def __str__(self):
        return "Орегано"

# === ФАБРИКА ДЛЯ ПАСТЫ ===
class PastaFactory(ABC):
    @abstractmethod
    def create_sauce(self) -> Sauce:
        pass

    @abstractmethod
    def create_filling(self) -> Filling:
        pass

    @abstractmethod
    def create_additive(self) -> Additive:
        pass

# 1. Фабрика для ПЕСТО
class PestoFactory(PastaFactory):
    def create_sauce(self):
        return Pesto()

    def create_filling(self):
        return VegetableFilling()  # Овощная начинка

    def create_additive(self):
        return Basil()  # Свежий базилик


# 2. Фабрика для КАРБОНАРА
class CarbonaraFactory(PastaFactory):
    def create_sauce(self):
        return CreamSauce()

    def create_filling(self):
        return CheeseFilling()

    def create_additive(self):
        return Basil()


# 3. Фабрика для МОРЕПРОДУКТОВ
class SeafoodFactory(PastaFactory):
    def create_sauce(self):
        return CreamSauce()

    def create_filling(self):
        return SeafoodFilling()

    def create_additive(self):
        return Chilli()


class Pasta:
    def __init__(self, factory: PastaFactory):
        self.factory = factory
        self._sauce = factory.create_sauce()
        self._filling = factory.create_filling()
        self._additive = factory.create_additive()

    def get_type(self):
        return self.__class__.__name__

    def get_sauce(self):
        return str(self._sauce)

    def get_filling(self):
        return str(self._filling)

    def get_additive(self):
        return str(self._additive)

    def __str__(self):
        return f"""
    Паста: {self.get_type()}
    Тип: {self.get_type()}
    Соус: {self.get_sauce()}
    Начинка: {self.get_filling()}
    Добавки: {self.get_additive()}
    """

class SpaghettiPesto(Pasta):
    def __init__(self):
        super().__init__(PestoFactory())

    def get_type(self):
        return "Спагетти с соусом Песто"


class SpaghettiCarbonara(Pasta):
    def __init__(self):
        super().__init__(CarbonaraFactory())

    def get_type(self):
        return "Спагетти Карбонара"

class FettuccineSeafood(Pasta):
    def __init__(self):
        super().__init__(SeafoodFactory())

    def get_type(self):
        return "Феттучини с морепродуктами"

print("ЗАДАНИЕ 2: Приложение для приготовления пасты")

pasta1 = SpaghettiPesto()
pasta2 = SpaghettiCarbonara()
pasta3 = FettuccineSeafood()

print("\n1. Вид пасты:", pasta1.get_type())
print("   Соус:", pasta1.get_sauce())
print("   Начинка:", pasta1.get_filling())
print("   Добавки:", pasta1.get_additive())

print("\n2. Вид пасты:", pasta2.get_type())
print("   Соус:", pasta2.get_sauce())
print("   Начинка:", pasta2.get_filling())
print("   Добавки:", pasta2.get_additive())

print("\n3. Вид пасты:", pasta3.get_type())
print("   Соус:", pasta3.get_sauce())
print("   Начинка:", pasta3.get_filling())
print("   Добавки:", pasta3.get_additive())

print("\nПолная информация о пасте Песто:")
print(pasta1)