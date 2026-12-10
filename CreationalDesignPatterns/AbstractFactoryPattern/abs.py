from abc import ABC, abstractmethod

# === Product Interfaces ===

class Burger(ABC):
    @abstractmethod
    def create_burger(self):
        pass

class Fries(ABC):
    @abstractmethod
    def create_fries(self):
        pass

# === Concrete Burger Products ===

class VegBurger(Burger):
    def create_burger(self):
        print("Veg Burger is ready")

class NonVegBurger(Burger):
    def create_burger(self):
        print("Non-Veg Burger is ready")

# === Concrete Fries Products ===

class VegFries(Fries):
    def create_fries(self):
        print("Veg Fries are ready")

class NonVegFries(Fries):
    def create_fries(self):
        print("Chicken Fries are ready")

# === Abstract Factory Interface ===

class MealFactory(ABC):
    @abstractmethod
    def create_burger(self) -> Burger:
        pass

    @abstractmethod
    def create_fries(self) -> Fries:
        pass

# === Concrete Factories ===

class VegMealFactory(MealFactory):
    def create_burger(self):
        return VegBurger()

    def create_fries(self):
        return VegFries()

class NonVegMealFactory(MealFactory):
    def create_burger(self):
        return NonVegBurger()

    def create_fries(self):
        return NonVegFries()

# === Client Code ===

def main(order_type):
    factories = {
        'Veg': VegMealFactory(),
        'NonVeg': NonVegMealFactory()
    }

    factory = factories.get(order_type)
    if not factory:
        print("Invalid order")
        return

    burger = factory.create_burger()
    fries = factory.create_fries()

    burger.create_burger()
    fries.create_fries()

# === Run ===

order = input("Enter your order (Veg/NonVeg): ")
main(order)
