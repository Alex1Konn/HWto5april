"""
Задача 1 — Класс Dog
Условие: Создай класс Dog, который описывает собаку.
Поля:
	name — имя собаки (строка)
	breed — порода (строка)
	age — возраст в годах (число)
Методы:
	bark() — выводит в консоль "Гав! Меня зовут [name]"
	info() — выводит "Порода: [breed], Возраст: [age] лет"
	isAdult() — возвращает true если возраст >= 3, иначе false
	humanAge() — возвращает возраст в человеческих годах (умножить на 7)
"""

class Dog:
  def __init__(description, name, breed, age):
    description.name = name
    description.breed = breed
    description.age = age
  
  def bark(description):
    return f'Гав! Меня зовут {description.name}'
  
  def info(description):
    return f'Порода: {description.breed}, Возраст: {description.age}'

  def isAdult(description):
    if description.age >= 3: return True
    else: return False
  
  def humanAge(description):
    return description.age * 7

dog_1 = Dog('Agata', 'mutt', 12)
dog_2 = Dog('Kim', 'mutt', 2)
print(dog_1.bark())
print(dog_1.info())
print(dog_1.isAdult())
print(dog_1.humanAge())
print()
print(dog_2.bark())
print(dog_2.info())
print(dog_2.isAdult())
print(dog_2.humanAge())

"""
Задача 2 — Класс Rectangle
Условие: Создай класс Rectangle, который описывает прямоугольник.
Поля:
	width — ширина (число)
	height — высота (число)
Методы:
	area() — возвращает площадь (width * height)
	perimeter() — возвращает периметр (2 * (width + height))
	isSquare() — возвращает true если ширина равна высоте
	scale(factor) — увеличивает ширину и высоту в factor раз
	toString() — возвращает строку "Прямоугольник [width]x[height]"

"""

class Rectangle:
  def __init__(self, width, height):
    self.width = width
    self.height = height

  def area(self):
    return self.width * self.height
  
  def perimeter(self):
    return 2 * (self.width + self.height)

  def isSquare(self):
    if self.width == self.height: return True
    else: return False

  def toString(self):
    return f"Прямоугольник {self.width}x{self.height}"

  def scale(self, factor):
    self.width *= factor
    self.height *= factor
    return self
rect_1 = Rectangle(7, 8)

print(rect_1.area())
print(rect_1.perimeter())
print(rect_1.isSquare())
print(rect_1.toString())
rect_1.scale(2)
print(rect_1.width)
print(rect_1.height)
