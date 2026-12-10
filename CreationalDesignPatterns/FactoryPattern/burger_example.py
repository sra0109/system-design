from abc import ABC, abstractmethod

#Product Interface
class Burger(ABC):
    @abstractmethod
    def create_burger(self):
        pass

#Concrete Products
class VegBurger(Burger):
    def create_burger(self):
        print("Veg burger is ready")

class NonVegBurger(Burger):
    def create_burger(self):
        print("Non Veg Burger is ready")


# Factory Interface
class BurgerFactory(ABC):
    @abstractmethod
    def return_burger(self):
        pass

#Concrete Factories
class VegBurgerFactory(BurgerFactory):
    def return_burger(self):
        return VegBurger().create_burger()

class NonVegBurgerFactory(BurgerFactory):
    def return_burger(self):
        return NonVegBurger().create_burger()
    
def main(request):
    dict = {'Veg' : VegBurgerFactory(), 'NonVeg' : NonVegBurgerFactory()}
    burger_obj = dict[request]
    burger_obj.return_burger()

request = input("Enter the order")
main(request)


