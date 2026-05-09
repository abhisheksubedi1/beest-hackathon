from calendar import Day


print("Hello, World!")
#variable declaration
x="Python"
print(type(x))

# double quotes and single quotes are the same
#python is case sensitive

a=12
A=39.8
print(a)
print(A)

"""
Day-2

#rules for variable names

Myvar= "Hello"
myvar= "World"
#case sensitive
#no whitespace
#no python keywords
#variables must start with letter or underscores
#no number at the beginning of variable name
print(Myvar)
print(myvar) 


#assigning multiple values 
x,y,z=1,4,9
print(x)
print(y)
print(z)
 
#asigning same value to multiple variables
a=b=c=30
print(a)
print(b)
print(c)

course=["csit","bca","bitm"]
lcc, nepathya, bmc = course
print(lcc)
print(nepathya) 
print(bmc)

#output variables

x="It"; y="is"; z="me"
print(x,y,z)
print(x+y+z)

a=10
b=4
print(a+b)
 
a="hello"
b=10
#print(a+b) #error, cannot add string and integer

#Global variables
x="happy"
def fun():
    print("I am "+x)
fun()

y="cool"
def secfuc():
    y="not sad"
    print("I am "+y)
secfuc()

print("I am "+ y)
#global keyword

y="cool"
def secfuc():
    global y
    y="not sad"
    print("I am "+y)
secfuc()

print("I am "+ y)
"""

#Day-3
#Data Types 
#type conversion
x=10
y=3.14
z="Python"
print(type(x))
print(type(y))
print(type(z))
a=float(x)
b=int(y)
c=str(z)
print(a)
print(b)
print(c)    

