class Vehicle:
    def move(self):
        print("The vehicle is moving")
class Car(Vehicle):
    def move(self):
        print("The car is driving")
class Bike(Vehicle):
    def move(self):
        print("The bike is pedaling")

car1 = Car()
bike1 = Bike()
car1.move()  # Output: The car is driving
bike1.move()  # Output: The bike is pedaling
