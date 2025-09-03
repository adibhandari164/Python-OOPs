from car import Car
from abc import ABC, abstractmethod

car1 = Car("Toyota", 2020, "Red", True)

#It's good practice to access class variables using the class name and not object name.
print(f"Car 1 has {Car.wheels} wheels.")



#The below is an abstract class. An abstract class can never be instanciated that is a object can never be created from it.
#An abstract class can only be inherited.
# All abstract methods in an abstract class must be implemented in the inherited class.

#The idea behind this is for example a vehicle can be a car, bike, truck etc. All vehicles have to go and stop but the way they go and stop is different. These abstractmethods acts as checks to make sure that all inherited classes have these methods implemented.
class Vehicle(ABC):
  @abstractmethod
  def go(self):
    print("The vehicle is moving.")
  
  @abstractmethod
  def stop(self):
    print("The vehicle has stopped.")


class Car(Vehicle):
  def go(self):
    print("The car is moving.")
  
  def stop(self):
    print("The car has stopped.")