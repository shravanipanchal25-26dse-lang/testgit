#simple person class
import math
class Person:
    dept = "Comp"

    def __init__(self,name,age):
        self.name = name
        self.age = age

    def getAge(self):
        return self.age

p1 = Person("izumi",1)
p2 = Person("deadpool",99)

print(p1.name)
print(p2.getAge())

# Circle

class Circle:
    
    def __init__(self,r):
            self.r = r

    def area(self):
         return math.pi*self.r*self.r

c1= Circle(21)
print(round(c1.area(),2))


# Class course info
class Course_info:
    
     def __init__(self,cllg_name,course_name,year):
          self.cllg_name = cllg_name
          self.course_name = course_name
          self.year = year

     def show_info(self):
          print("My course is \t",self.course_name,"\t of duration", self.year,"\t at",self.cllg_name)
     
co1 = Course_info("Saraswati","AIML",3)
co2 = Course_info("Saraswati","IT",2)

co1.show_info()
co2.show_info()

print(co1.cllg_name)
print(co2.course_name)
        


          