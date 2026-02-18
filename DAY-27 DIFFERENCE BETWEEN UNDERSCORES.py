# 18-2-26    DAY-27

#                                                                  DIFFERENCE BETWEEN _ AND _ _ :

'''WE GENERALLY USE IT FOR A PRIVATE VARIABLES THAT MEANS WHENEVER WE USE DOUBLE-LEADING UNDERSCORE FOR A VARIABLE OUR PYTHON INTERPRETER TREATS IT AS A SPECIAL VARIABLE
 TO AVOID NAME CONFLIX WITH METHODS IN INNER CLASSES'''

'''class employee():
    def __init__(self):
        self.name="Hani" #public variable
        self._mail="Hani@gmail.com" #public variable
        self.__salary=100000 #private variable
a=employee()
print(dir(a))
print(a.name)
print(a._mail)
#print(a.__salary)  #attribute error
print(a._employee__salary)'''


# TASK

'''class employee1():
    def __init__(self):
        self.name1="Hani" #public variable
        self._mail1="Hani@gmail.com" #public variable
        self.__salary1=100000 #private variable
        
class employee2():
    def __init__(self):
        self.name2="Manju" #public variable
        self._mail2="Manju@gmail.com" #public variable
        self.__salary2=1000000 #private variable

a=employee1()
print(dir(a))
print(a.name1)
print(a._mail1)
print(a._employee1__salary1)

b=employee2()
print(dir(b))
print(b.name2)
print(b._mail2)
print(b._employee2__salary2)'''

#                                                               POLYMORPHISM

#                                                           OPERATOR OVER-LOADING

#same operator used no.of times but behaves differently for different datatypes

#getitem == index

'''a=2;b=5
print(a+b)
print(a.__add__(b))
print(a.__add__(4))
print(a.__sub__(1))
print(a.__mul__(5))
print(a.__pow__(b))
#print(a.__div__(2)) it will not work
print(a.__ge__(1)) #ge=greaterthan equalto
print(a.__le__(10)) #le=lessthan equalto
print(a.__eq__(b)) # eq=equalto


a=[1,2,3,4,5];b=[6,7,8,9,10]
print(a.__add__(b))
print(a.__getitem__(3))
print(b.__getitem__(4))


a="Hani";b="R"
print(a.__add__(b))
print(a.__add__(" "+b))
print("Manju".__add__(" R"))'''


#                                                          OPERATOR OVER-RIDING

class A():
    def __init__(self,a):
        self.a=a
    def __add__(self,value):
        return self.a*value.b

class B():
    def __init__(self,b):
        self.b=b

x=A(4)
y=B(6)
print(x+y) #operation should be function name if + fun name=add














