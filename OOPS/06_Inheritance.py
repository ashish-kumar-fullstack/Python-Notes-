# Inheritance allows one class to reuse the functionality of another class.
# - Parent class: Base class.
# - Child class: Derived class.

class Animal:

    def eat(self):
        print("Animal is eating")

class Dog(Animal):

    def bark(self):
        print("Dog is barking")

d = Dog()

d.eat()
d.bark()