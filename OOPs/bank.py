'''
# class bank
class bank:

    def __init__(self,acc_no,balc):
        self.acc_no = acc_no
        self.balc = balc

    def deposit(self,amt):
        self.balc = self.balc+amt
        print("Balance = ",self.balc)

b1 = bank(1234,10000)
b1.deposit(2000)


# DAY 6

# Class Calculation
class Calculation:

    def __init__(self,a,b):
        self.a = a
        self.b = b
    
    def add(self):
        print("The addition is",self.a+self.b)

    def sub(self):
        print("The subtraction is",self.a-self.b) 
    
    def mul(self):
        print("The multiplication is",self.a*self.b)
    
    def div(self):
        print("The division is",self.a/self.b)

c1 = Calculation(10,8)
c1.add()
c1.sub()
c1.mul()
c1.div()

# Class shape

import math
class shape: # parent class

    def calc_area():
        pass

    def calc_peri():
        pass

class Circle(shape): # child class

    def __init__(self,r):
        self.r = r

    def calc_area(self):
        print("The Area is ",math.pi * self.r * self.r)

    def calc_peri(self):
        print("The Perimeter is ",math.pi * self.r)

c2 = Circle(7)
c2.calc_area()
c2.calc_peri()

# class Animal - ineheritance

class Animal:

    def leggs():
        pass

    def getname():
        pass

class Dog(Animal):

    def __init__(self,legs,name):
        self.legs = legs
        self.name = name
            
    def leggs(self):
        return self.legs

    def getname(self):
        return self.name    

d1 = Dog(4,"dogesh bhai")
print(f"My dog name is {d1.getname()} and it has {d1.leggs()} legs")


# Class Company - super keyword

class Company:
    def get_company_name(self):
        print("In parent class company")
        return 'Google'

class Employee(Company):
    def info(self):
        # Calling the superclass method using super()function
        c_name = super() .get_company_name()
        print("Sonal works at", c_name)

# Creating object of child class
emp = Employee()
emp.info()
#emp.get_company_name()


# class carr - multilevel

class vehicle:

    def vinfo(self):
        print("in class vehicle")

class car(vehicle):

    def cinfo(self):
        print("in class car")

class sportscar(car):

    def sinfo(self):
        print("in car sports car")

car1 = sportscar()
car1.sinfo()
car1.cinfo()
car1.vinfo()

# class child - multiple

class mom:

    def minfo(self):
        print("in class mom")

class dad:

    def dinfo(self):
        print("in class dad")

class child(mom,dad):

    def cinfo(self):
        print("in class child inheritating mom nd dad")

c1 = child()
c1.minfo()
c1.dinfo()
c1.cinfo()

# class employee - multiple
class Person:
    def person_info(self, name, age):
        print('Inside Person class')
        print('Name:', name, 'Age:', age)

# Parent class 2
class Company:
    def company_info(self, company_name, location):
        print('Inside Company class')
        print('Name:', company_name, 'location:', location)

# Child class
class Employee(Person, Company):
    
    def __init__(self,name, age,company_name, location,salary,skill):
        self.name = name
        self.age = age
        self.company_name = company_name
        self.location = location
        self.salary = salary
        self.skill = skill
        
    def Employee_info(self):
        print('Inside Employee class')
        print('Salary:', self.salary, '\tSkill:', self.skill)

    def info(self):
        print(f"Myself {self.name},I'm {self.age} this year.I work in {self.company_name} at {self.location}. My salary is {self.salary} with {self.skill}.")

emp = Employee("izumi",21,"Riot","Mumbai Server","0VP","skill issue")

emp.info()


# class vehicle - hierarchichal inheritance
class Vehicle: #parent1
    def info(self):
        print("This is Vehicle")

class Car(Vehicle): #child 1
    def car_info(self, name):
        print("Car name is:", name)

class Truck(Vehicle):#child 2
    def truck_info(self, name):
        print("Truck name is:", name)

obj1 = Car()
obj1.info()
obj1.car_info('BMW')

obj2 = Truck()
obj2. info()
obj2. truck_info('Ford')

#class student nad student managaement system
class Student:
    def __init__(self, name,roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)

class StudentManagementSystem:
    def __init__(self):
        self.studentsList = []

    def add_stud(self,name,roll_no, marks):
        student = Student(name,roll_no, marks)
        self.studentsList.append(student)
        return True

    def display_stud(self):

        for student in self.studentsList:
            student.display()

    def find_student(self,roll_no):
        for student in self.student_list:
            if student.roll_no == roll_no:
                return student
        return None

def main():
        
    sms = StudentManagementSystem()

    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Find Student by Roll Number")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

 
        if choice == "1":
            name = input("Enter student name: ")
            roll_no = input("Enter roll number: ")
            marks = float(input("Enter marks: "))
            sms.add_stud(name, roll_no, marks)
            print("Student added successfully!")

        elif choice == "2":
            print("\n--- Student Records ---")
            sms.display_stud()

        elif choice == "3":
            roll_no = input("Enter roll number to search: ")
            sms.find_student(roll_no)

        elif choice == "4":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()

# DAY 7
    
def find_emp(self,id):
        for emp in self.empList:
            if emp.id == id:
                return emp
        return None

elif choice == "3":
            emp_id = input("Enter employee id to search: ")
            sms.find_emp(emp_id)

                
#class Employee and employee system
class Employee:
    def __init__(self, id, name,salary):
        self.id = id
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee id :", self.id)
        print("Employee Name:", self.name)
        print("Employee salary:", self.salary)

class EmployeeManagementSystem:
    def __init__(self):
        self.empList = []

    def add_emp(self,id, name,salary):
        emp = Employee(id, name,salary)
        self.empList.append(emp)
        return True

    def display_emp(self):

        for emp in self.empList:
            emp.display()

def main():
        
    sms = EmployeeManagementSystem()

    while True:
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. Display All Employee")
        print("3. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            id = input("Enter employee id: ")
            name = input("Enter employee name: ")
            salary = float(input("Enter employee salary: "))
            sms.add_emp(id, name,salary)
            print("Employee added successfully!")

        elif choice == "2":
            print("\n--- Employee Records ---")
            sms.display_emp()

        elif choice == "3":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3.")

if __name__ == "__main__":
    main()
'''
    

# class shopping
class Product:
    def __init__(self, product_id, name, price):
        self.product_id = product_id
        self.name = name
        self.price = price

    def display(self):
        print(f"{self.product_id}. {self.name} - {self.price:.2f}")


class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_to_cart(self, product, quantity):
        if product.product_id in self.items:
            self.items[product.product_id]["quantity"] += quantity
        else:
            self.items[product.product_id] = {
                "product": product,
                "quantity": quantity,
            }

    def display_cart(self):
        if not self.items:
            print("\nYour cart is empty.")
            return

        print("\n--- Your Cart ---")
        for entry in self.items.values():
            prod = entry["product"]
            qty = entry["quantity"]
            line_total = prod.price * qty
            print(f"{prod.name} x {qty} = {line_total:.2f}")

    def calculate_final_pricing(self):
        return sum(
            entry["product"].price * entry["quantity"]
            for entry in self.items.values()
        )


def display_products(products):
    print("\n--- Available Products ---")
    for product in products.values():
        product.display()



def shop(products):
    cart = ShoppingCart()

    while True:
        display_products(products)
        print("\nOptions:")
        print("Enter a Product ID to add to cart")
        print("Enter 'v' to view cart")
        print("Enter 'c' to checkout and get final pricing")

        choice = input("Your choice: ").strip()

        if choice == "v":
            cart.display_cart()

        elif choice == "c":
            if not cart.items:
                print("Cart is empty. Add at least one item before checkout.")
                continue

            cart.display_cart()
            final_total = cart.calculate_final_pricing()
            print("-" * 28)
            print(f"Final Price: {final_total:.2f}")
            print("Thank you for shopping!")
            break

        else:
            try:
                prod_id = int(choice)
            except ValueError:
                print("Invalid input. Enter a valid Product ID, 'v', or 'c'.")
                continue

            if prod_id not in products:
                print("Product ID not found.")
                continue

            try:
                qty = int(input(f"Enter quantity for {products[prod_id].name}: "))
                if qty <= 0:
                    print("Quantity must be greater than 0.")
                    continue
            except ValueError:
                print("Invalid quantity. Enter a whole number.")
                continue

            cart.add_to_cart(products[prod_id], qty)
            print(f"Added {qty} x {products[prod_id].name} to cart.")


def main():
    products = {
        1: Product(1, "Wireless Mouse", 799.0),
        2: Product(2, "Mechanical Keyboard", 2499.0),
        3: Product(3, "USB-C Hub", 1299.0),
        4: Product(4, "Laptop Stand", 999.0),
    }

    shop(products)


if __name__ == "__main__":
    main()
