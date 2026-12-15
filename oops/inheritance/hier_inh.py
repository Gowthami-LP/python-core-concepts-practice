# Parent class
class Animal:
    def eat(self):                            # Parent class method
        print("Animal is eating")
# First child class inherits Animal
class Dog(Animal):
    def bark(self):                           # Dog class method
        print("Dog is barking")
# Second child class inherits Animal
class Cat(Animal):
    def meow(self):                           # Cat class method
        print("Cat is meowing")
# Creating Dog object
dog = Dog()
dog.eat()                                     # Calling parent class method
dog.bark()                                    # Calling Dog class method
# Creating Cat object
cat = Cat()
cat.eat()                                     # Calling parent class method
cat.meow()                                    # Calling Cat class method