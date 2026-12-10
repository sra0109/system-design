#simple vehicle problem

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def create_vehicle(self):
        pass

class Car(Vehicle):
    def create_vehicle(self):
        print("Creating Car")
    
class Bike(Vehicle):
    def create_vehicle(self):
        print("Creating bike")

#  if every time we are adding lorry tempo our if else cases increases
def main():
    type = input()
    vehicle : Vehicle
    if(type == 'car'):
        vehicle = Car()
    elif(type == 'bike'):
        vehicle = Bike()
    vehicle.create_vehicle()

main()

# The Factory Method Design Pattern is a creational design pattern 
# that provides an interface for creating objects in a superclass, 
# allowing subclasses to alter the type of objects that will be created. 

 