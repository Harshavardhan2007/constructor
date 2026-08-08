#object intialization
'''class details():
    #creating a constructor
    def __init__(self,name,age,place):
        self.name=name
        self.place=place
        self.age=age
    def display(self):
        print(self.name,self.age,self.place)
a=details("pooja",28,"vja")
print(dir(a))
a.display()'''
'''class details():
    def __init__(self):
        self.name=input()
        self.age=int(input())
        self.place=input()
    def display(self):
        print(self.name,self.age,self.place)
a=details()
a.display()'''
'''class details():
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=details(input("name"),int(input("age")),input("place"))
a.display()'''
#difference between _ and __
'''class employee():
    def __init__(self):
        self.name="pooja"
        self._mailid="pooja@codegnan.com"
        self.__salary=3000#private variable
a=employee()
print(dir(a))
print(a.name)
print(a._mailid)
#print(a.__salary)#error
print(a._employee__salary)'''
'''class employee():
    def __init__(self):
        self.name="pooja"
        self._mailid="pooja@codegnan.com"
        self.__salary=3000#private variable
class employee2():
    def __init__(self):
        self.name="harsha"
        self._mailid="harsha@codegnan.com"
        self.__salary=40000 #private variable
a=employee()
print(dir(a))
print(a.name)
print(a._mailid)
#print(a.__salary)#error
print(a._employee__salary)
b=employee2()
print(dir(a))
print(b.name)
print(b._mailid)
#print(a.__salary)#error
print(b._employee2__salary)'''
#polymorphism
#operator overloading
a=2;b=4
print(a+b)
print(a.__add__(b))
print(a.__add__(3))
print(a.__sub__(1))
print(a.__mul__(6))
print(a.__pow__(2))
print(a.__eq__(2))
print(a.__le__(5))
print(a.__ge__(10))
print(a.__ge__(1))
a=[2,3,4,5,6];b=[6,7,8,9,10]
print(a.__add__(b))
print(a.__getitem__(3))
a="code";b="course"
print(a.__add__("" +b))
print("pooja".__add__(" "+"ch").title())
#operator overiding
class A():
    def __init__(self,a):
        self.a=a
    def __add__(self,value):
        return self.a*value.b
class B():
    def __init__(self,b):
        self.b=b
x=A(4)
y=B(5)
print(x+y)




