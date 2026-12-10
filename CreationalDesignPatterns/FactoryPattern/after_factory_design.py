
#simple vehicle problem
"""
The Factory Method Design Pattern is a creational design pattern that provides an interface 
for creating objects in a superclass, allowing subclasses 
to alter the type of objects that will be created. 
This pattern is particularly useful when the exact types of 
objects to be created may vary or need to be determined at runtime, 
enabling flexibility and extensibility in object creation.
https://www.geeksforgeeks.org/factory-method-for-designing-pattern/ 
 """

from abc import ABC, abstractmethod

class Vehicle(ABC): #product interface
    @abstractmethod
    def create_vehicle(self):
        pass

class Car(Vehicle): #concrete products
    def create_vehicle(self):
        print("Creating Car")
    
class Bike(Vehicle): 
    def create_vehicle(self):
        print("Creating bike")

class VehicleFactory(ABC): #factory interface
    @abstractmethod
    def get_vehicle(self):
        pass

class BikeVehicle(VehicleFactory): #concrete factories
    def get_vehicle(self):
        return Bike()
    
class CarVehicle(VehicleFactory): #concrete factories
    def get_vehicle(self):
        return Car()

def getVehicle(type): 
    vehicles = {'car': CarVehicle(), 'bike': BikeVehicle()}
    return vehicles[type].get_vehicle()


# https:dwferlgbfejf/LOADSAPDATA
# /LOADGLACCOUNTS
#  if every time we are adding lorry tempo our if else cases increases
def main():
    type = input()
    vehicle = getVehicle(type)
#     vehicle : Vehicle
#     if(type == 'car'):
#         vehicle = Car()
#     elif(type == 'bike'):
#         vehicle = Bike()
    vehicle.create_vehicle()

main()




#  Vehicle serves as the Product interface, defining the common method printVehicle() that all concrete products must implement.
# TwoWheeler and FourWheeler are concrete product classes representing different types of vehicles, implementing the printVehicle() method.
# VehicleFactory acts as the Creator interface (Factory Interface) with a method createVehicle() representing the factory method.
# TwoWheelerFactory and FourWheelerFactory are concrete creator classes (Concrete Factories) implementing the VehicleFactory interface to create instances of specific types of vehicles.