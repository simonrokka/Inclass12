from itertools import product


class Food:
    def __init__(self, name, calories):
        self.name = name
        self.calories = calories
    def print_info(self):
        print(f"Name: {self.name}, calories: {self.calories}")

class Fruit(Food):
    def __init__(self, name, calories, is_sweet):
        super().__init__(name, calories)
        self.is_sweet = is_sweet

    def print_info(self):
        super().print_info()
        print(f"Sweet: {"Yes" if self.is_sweet else "No"}")

class Vegetable(Food):
    def __init__(self, name, calories, is_leafy):
        super().__init__(name, calories)
        self.is_leafy = is_leafy

    def info(self):
        super().info()
        print(f"Leafy: {"Yes" if self.is_leafy else "No"}")





class Store:
    def __init__(self):
        self.inventory = {}

    def add_product(self, food_obj):
        self.inventory[food_obj.name.lower()] = food_obj

    def show_inventory(self):
        print("Available products: ")
        for item in self.inventory.values():
            item.print_info()

    def buy(self, product_name):
        name = product_name.lower()
        if name in self.inventory:
            return self.inventory[name]
        else:
            return None

class Smoothie:
    def __init__(self, name, ingredients):
        self.name = name
        self.ingredients = ingredients

        total = 0
        for item in ingredients:
            total += item.calories
            self.total_calories = total

    def smoothie_info(self):
        print(f"Smoothie name: {self.name}")
        print("Ingredients: ")
        for item in self.ingredients:
            print('-', item.name)

        print("Total calories: ", self.total_calories)

    def smoothie_info(self):
        print(f"Smoothie name {self.name}")
        print("Ingredients: ")
        for item in self.ingredients:
            print('-', item.name)
        print("Total calories: ", self.total_calories)

b = Fruit("banana", 150, True)
c = Vegetable("Spanich", 100, True)
alepa = Store()
alepa.add_product(b)
alepa.add_product(c)
alepa.show_inventory()
alepa.add_product(Fruit("Apple", 60, True))
alepa.add_product(Fruit("Tomato", 66, False))
alepa.add_product(Vegetable("Kele", 20, True))
alepa.add_product(Vegetable("Cucumber", 10, False))

ingredients = []
print("Welcome to Alepa!!")
alepa.show_inventory()

while True:
    i = input("Add an ingredient to your smoothie (empty to quit): ")
    if i == "":
        break

    products = alepa.buy(i)
    if product:
        ingredients.append(product)
        print(f"Added {product.name}.")

    else:
        print("No items in store!!!")

#lets make smoothie

if len(ingredients) == 0:
    print("No items were found!!!")

smoothie = Smoothie("Best smoothie", ingredients)
smoothie.smoothie_info()














