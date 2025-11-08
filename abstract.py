from abc import ABC, abstractmethod

# Abstract base class
class Vehicle(ABC):

    @abstractmethod
    def start_engine(self):
        pass

# Subclass - Bike
class Bike(Vehicle):

    def start_engine(self):
        return "Bike engine started"

# Subclass - Car
class Car(Vehicle):

    def start_engine(self):
        return "Car engine started"

# Creating instances
bike = Bike()
car = Car()

# Calling methods
print(bike.start_engine())
print(car.start_engine())
