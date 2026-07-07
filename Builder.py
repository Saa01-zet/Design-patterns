class Pizza:

    def __init__(self):
        self.dough = None
        self.sauce = None
        self.cheese = None
        self.toppings = []

    def __str__(self):
     return f"Пицца: тесто - {self.dough}, соус - {self.sauce}, сыр - {self.cheese}, начинка - {', '.join(self.toppings)}"


class PizzaBuilder:

    def __init__(self):
        self.pizza = Pizza()

    def set_dough(self, dough):
        self.pizza.dough = dough
        return self

    def set_sauce(self, sauce):
        self.pizza.sauce = sauce
        return self

    def set_cheese(self, cheese):
        self.pizza.cheese = cheese
        return self

    def add_topping(self, topping):
        self.pizza.toppings.append(topping)
        return self

    def build(self):
        return self.pizza

class PizzaDirector:

    @staticmethod
    def create_pepperoni():
        return (PizzaBuilder()
                .set_dough("Традиционное")
                .set_sauce("Томатный")
                .set_cheese("Моцарелла")
                .add_topping("Пепперони")
                .add_topping("Перец чили")
                .build())

    @staticmethod
    def create_margarita():
        return (PizzaBuilder()
                .set_dough("Тонкое")
                .set_sauce("Томатный")
                .set_cheese("Моцарелла")
                .add_topping("Базилик")
                .add_topping("Помидоры черри")
                .build())

    @staticmethod
    def create_gourmet():
        return (PizzaBuilder()
                .set_dough("Пышное")
                .set_sauce("Белый")
                .set_cheese("Пармезан")
                .add_topping("Грибы")
                .add_topping("Ветчина")
                .add_topping("Оливки")
                .build())


print("ЗАДАНИЕ 1: Тестирование паттерна Builder")
pizza = (PizzaBuilder()
         .set_dough("Тонкое")
         .set_sauce("Острый томатный")
         .set_cheese("Моцарелла")
         .add_topping("Колбаса")
         .add_topping("Перец")
         .build())
print("Самостоятельная сборка:")
print(pizza)

pizza2 = PizzaDirector.create_pepperoni()
print("\nСтандартная пицца - Пепперони:")
print(pizza2)

pizza3 = PizzaDirector.create_margarita()
print("\nСтандартная пицца - Маргарита:")
print(pizza3)

pizza4 = PizzaDirector.create_gourmet()
print("\nСтандартная пицца - Гурман:")
print(pizza4)