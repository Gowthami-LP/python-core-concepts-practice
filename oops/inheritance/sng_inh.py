# Parent class
class Animal:

    def eat(self):                       # Parent class method
        print("Animal is eating")


# Child class inherits Animal
class Dog(Animal):

    def bark(self):                      # Child class method
        print("Dog is barking")


# Creating child class object
dog = Dog()

dog.eat()                                  # Calling parent class method
dog.bark()                                 # Calling child class method