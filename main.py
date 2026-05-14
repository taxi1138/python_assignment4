class Animal:
	def __init__(self,name):
		self.name = name

	def speak(self):
		return "Animal makes sound"

class Dog(Animal):
	def __init__(self, name):
		super().__init__(name)

	def speak(self):
		return "Dog barks"



#TASK2
class Flyable:
	def fly(self):
		return "Object flies"

class Swimmable:
	def swim(self):
		return "Object can swim"

class Duck(Flyable, Swimmable):
	def fly(self):
		return "Duck can fly"

	def swim(self):
		return "Duck can swim"


#TASK 3:
class Person:
	def __init__(self,name,age):
		self.name = name
		self.age = age

class Student(Person):
	def __init__(self,name,age,major):
		super().__init__(name,age)
		self.major = major

	def display_info(self):
		return f"Name: {self.name}, Age: {self.age}, Major: {self.major}"

#TASK 4:
class Engine:
	def __init__(self, horsepower):
		self.horsepower = horsepower

	def show_engine(self):
		return f"Engine has horsepower of {self.horsepower}"

class Car(Engine):
	def __init__(self,brand, engine):
		if not isinstance(engine, Engine):
			engine = "null"
		self.engine = engine
		self.brand = brand

	def show_car(self):
		return f"{self.brand} has an engine of {self.engine.show_engine()} horsepower"

#TASK 6:
class Shape:
	def area(self):
		return 0

class Rectangle(Shape):
	def __init__(self,first_side,second_side):
		self.first_side = first_side
		self.second_side = second_side

	def area(self):
		return f"Rectangle area: {self.first_side * self.second_side}"


class Circle(Shape):
	def __init__(self, radius):
		self.radius = radius

	def area(self):
		return f"Circle area: {3.14 * (self.radius**2)}"

#TASK 7:
class School:
	def __init__(self, members):
		self.members = []

	def add_member(self, member):
		if not isinstance(member, Person):
			member = "unknown member"
		self.members.append(member)

	def show_members(self):
		for member in self.members:
			print(f"{member.name} is a {member.get_role()}")


class Person:
	def __init__(self,name):
		self.name = name

	def get_role(self):
		return "person is abstract"

class Student_(Person):
	def __init__(self, name):
		super().__init__(name)

	def get_role(self):
		return "Student"

class Teacher(Person):
	def __init__(self,name):
		super().__init__(name)

	def get_role(self):
		return "Teacher"

#TASK 8:
import math_tools as mt

print(mt.square(5))
print(mt.cube(5))

#TASK 9:
from math import sqrt, factorial

num = int(input("Input a number: "))
print(f"square root: {sqrt(num)}")
print(f"factorial: {factorial(num)}")

#TASK 10:
import random as r

print(r.randint(1,100))

#TASK 11:
import mypackage.calculator as cl
import mypackage.greetings as gt

gt.say_hello("Alex")
cl.add(5,10)

#TASK 12:
import re

def is_valid_email(email):
	regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
	if re.match(regex, email):
		return True
	return False

#TASK 13:
import unittest

def square(x):
	return x*x

def cube(x):
	return x * x * x

def add(a, b):
	return a + b


class TestMathFunctions(unittest.TestCase):
	def test_square(self):
		self.assertEqual(square(4), 16)

	def test_cube(self):
		self.assertEqual(cube(2), 8)

	def test_add(self):
		self.assertEqual(add(2, 3), 5)

if __name__ == "__main__":
	unittest.main()






