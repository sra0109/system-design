from abc import ABC, abstractmethod

# === Product ===
class Pizza:
    def __init__(self):
        self.size = None
        self.cheese = False
        self.pepperoni = False
        self.bacon = False

    def __str__(self):
        return f"Pizza(size={self.size}, cheese={self.cheese}, pepperoni={self.pepperoni}, bacon={self.bacon})"

# === Builder Interface ===
class PizzaBuilderInterface(ABC):
    @abstractmethod
    def set_size(self, size): pass

    @abstractmethod
    def add_cheese(self): pass

    @abstractmethod
    def add_pepperoni(self): pass

    @abstractmethod
    def add_bacon(self): pass

    @abstractmethod
    def build(self): pass

# === Concrete Builder ===
class PizzaBuilder(PizzaBuilderInterface):
    def __init__(self):
        self.pizza = Pizza()

    def set_size(self, size):
        self.pizza.size = size
        return self

    def add_cheese(self):
        self.pizza.cheese = True
        return self

    def add_pepperoni(self):
        self.pizza.pepperoni = True
        return self

    def add_bacon(self):
        self.pizza.bacon = True
        return self

    def build(self):
        return self.pizza

# === Director ===
class Director:
    def __init__(self, builder: PizzaBuilderInterface):
        self.builder = builder

    def build_veg_pizza(self):
        return self.builder.set_size("Medium").add_cheese().build()

    def build_meat_pizza(self):
        return self.builder.set_size("Large").add_cheese().add_bacon().add_pepperoni().build()

# === Usage ===
builder = PizzaBuilder()
director = Director(builder)

veg_pizza = director.build_veg_pizza()
print(veg_pizza)

meat_pizza = director.build_meat_pizza()
print(meat_pizza)
