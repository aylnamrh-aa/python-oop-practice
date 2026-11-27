#1


class Car:
  def __init__(self, brand, model, year):
    self.brand = brand
    self.model = model
    self.year = year

  def show_info(self):
    print(f" {self.brand} {self.model} , {self.year}")

car1 = Car("Toyota", "Prado", 2014)
car1.show_info()

#2
class Product:
  def __init__(self, name, price, count):
    self.name = name
    self.price = price
    self.count = count

  def total_price(self):
    return self.price * self.count

p1 = Product("Camera", 180, 2)
print(p1.total_price())


#3
class Student:
  def __init__(self,name,score):
    self.name=name
    self.score=score
  def get_result(self):
    if self.score>=90:
      return f"{self.name}- Excellent"
    elif self.score >=50:
      return f"{self.name} - Passed"
    else:
      return f"{self.name}- Failed"
p1=Student("Nigar", 95)
print(p1.get_result())

#4
class BankAccount:
  def __init__(self,owner,balance):
    self.owner=owner
    self.balance=balance
  def deposit(amount):
    balance+=amount
    return balance
  def withdraw(amount):
    if amount>balance:
      return f" Insufficient balance "
    else:
      balance-=amount
      return balance
  def show_balance(self):
    return f" {self.owner} hesabinda {self.balance} AZN var" 
p1=BankAccount("Ali", 250)
print(p1.show_balance())

#5
class Book:
  def __init__(self,title,author,pages):
    self.title=title
    self.author=author
    self.pages=pages
  def is_long_book(self):
    if self.pages>300:
      return "Long book"
    else:
      return "Short book"
p1=Book("fyg","yugj",238)
print   (p1.is_long_book()) 

#6
class Employee:
    def __init__(self,name,position,salary,bonus):
        self.name=name
        self.position=position
        self.salary=salary
        self.bonus=bonus
    def calculate_total_salary(self):
        return f"{self.salary + self.bonus} "
    def show_info(self):
        return f"{self.name} works as a {self.position} . Total salary {self.calculate_total_salary()} AZN"
p1=Employee("Murad","developer",1500,300)
print(p1.show_info())

#7
class Temperature:
  def __init__(self,degree):
    self.degree=degree
  def get_status(self): 
    if self.degree<0:
      return "Cold"
    elif self.degree>=0 and self.degree<=25:
      return "Normal"
    elif self.degree>25 and self.degree<=35:
      return "Hot"
    else:
      return "Very hot"

p1=Temperature(40)
print(p1.get_status())

#8

class Order:
  def __init__(self,customer,items):
    self.customer=customer
    self.items=items
  def calculate_total(self):
    total=0
    for i in self.items:
      total+=i["price"]*i["count"]
    return total




p1=Order("Ali", [{"name": "GPS", "price": 100, "count": 2}, {"name": "Sensor", "price": 50, "count": 3}])


print(p1.calculate_total())   


#9
class Contact:
  def __init__(self,name,phone):
    self.name=name
    self.phone=phone
  def clean_phone(self):
    self.phone = self.phone.replace(" ", "")
    self.phone = self.phone.replace("-", "")
    self.phone = self.phone.replace("+", "")
    return self.phone

p1=Contact("Aylin","+994 50 123-45-67")
print(p1.clean_phone())

#10
class StockItem:
  def __init__(self,name,count):
    self.name=name
    self.count=count
  def check_stock(self):
    if self.count==0:
      return f"{self.name} is out of stock"
    elif self.count>=1 and self.count<=5:
      return f"{self.name} is low in stock "
    else:
      return f"{self.name} is in stock"
p1=StockItem("Camera",4)
print(p1.check_stock())

#11
class Movie:
  def __init__(self,title,duration,rating):
    self.title=title
    self.duration=duration
    self.rating=rating
  def show_movie(self):
    return f"{self.title}-{self.duration} minute-Rating:{self.rating}" 
  def is_high_rated(self):
    if self.rating>=8:
      return f"Highly rated movie"
    else:
      return f"Average-rated movie"
p1=Movie("Inception",148,8.8) 
print(p1.show_movie())
print(p1.is_high_rated())

#12
class Task:
  def __init__(self,title,status):
    self.title=title
    self.status=status
  def mark_done(self):
    self.status="Done"
    return self.status
  def show_task(self):
    return f"{self.title}-{self.status}"
p1=Task("Report hazirlamaq","incomplete")
p1.mark_done()
print(p1.show_task()) 

#13
class Group:
  def __init__(self,group_name):
    self.group_name=group_name
    self.students=[]
  def add_student(self,name):
    self.students.append(name)
    return self.students
  def remove_student(self,name):
    self.students.remove(name)
    return self.students
  def show_students(self):
    return self.students
p1=Group("Python")
p1.add_student("Nigar")
p1.add_student("Nergiz")
p1.remove_student("Nergiz")
print(p1.show_students()) 

#14
class PriceList:
  def __init__(self):
    products={}
    self.products=products
  def add_product(self,name, price):
    self.products[name]=price
    return self.products
  def update_price(self,name, new_price):
    self.products.update({name: new_price})
    return self.products
  def get_price(self,name):
    if name in self.products:
      return self.products[name]
    else:
      return  "Product not found"
p1=PriceList()
p1.add_product("Camera", 180)
p1.update_price("Camera", 135)
print(p1.get_price("Camera"))

#15
class Client:
  def __init__(self,name,balance,services):
    self.name=name
    self.balance=balance
    self.services=services
  def get_status(self):
    if self.balance<0 and "GPS" in self.services:
      return f"{self.name}: GPS service is active, but there is an outsanding debt"
    elif self.balance==0:
      return f"{self.name}: No outstanding debt"
    else:
      return f"{self.name}: There is an overpayment"

p1=Client("Bravo", -23 ,["GPS","Camera"])
print(p1.get_status())
