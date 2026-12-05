from pydantic import BaseModel, EmailStr, Field

'''
class Product(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    price: float = Field(gt=0, lt=100,description="Must be greater than zero")
    contact_email: EmailStr

item = Product(title="Laptop", price=909.369, contact_email="sales@example.com")


class Salary(BaseModel):
    name : str = Field(min_length=5,max_length=100)
    salary: float = Field (gt=30000,lt=500000,description="Must be greater than 30k and less than 5lakhs")
    contact_mail:EmailStr

entryy = Salary(name="izumi", salary="111000",contact_mail="izumi@riot.com")
'''

class Student(BaseModel):
    name : str = Field(min_length=3,max_length=30)
    email:EmailStr
    age: int = Field (gt=18,description="Student should be above 18 yrs of age")


sname = str(input("Enter your name: "))
semail = str(input("Enter your email: "))
age = int(input("Enter your Age: "))

entryy = Student(name=sname, email=semail, age=age)