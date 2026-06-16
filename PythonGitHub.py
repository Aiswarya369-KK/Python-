# Default Constructor
"""ss students:
    def __init__(self):
        self.name="Arjun"

    def display(self):
        print(self.name)

p = students()
p.display()

#Parameterized Constructor
class Addiction:
    def __init__(self,f,s):
        self.first= f
        self.second=s
    def display(self):
        print("First number=",self.first)
        print("Second number=",self.second)
        print("Addiction=",self.answer)
    def calculate(self):
        self.answer= self.first+self.second

obj1= Addiction(100,200)
obj1.calculate()
obj1.display()"""

#Copy constructor

class Myclass:
    def __init__(self,value):
        self.value=value
    def copy(self):
        new=Myclass(self.value)
        return new

P1=Myclass(42)
P2=P1.copy()
print(P1.value)









































#Deafault Consrtuctor 

"""ss Employee:
     def __init__(self):
         print("Employee object created")

     def display(self):
         print("Welcome Employee")

e1 = Employee()
e1.display()

#Parameterized constructor

class Student:
     def __init__(self, name, roll_no):
         self.name = name
         self.roll_no = roll_no

     def display(self):
         print("Name:", self.name)
         print("Roll No:", self.roll_no)

s1 = Student("Arun", 101)
s1.display()

class Mobile:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def display(self):
        print("Brand:", self.brand)
        print("Price:", self.price)

m1 = Mobile("Samsung", 30000)

# Copy constructor
m2 = Mobile(m1.brand, m1.price)


print("Original Object")
m1.display()

print("\nCopied Object")
m2.display()"""