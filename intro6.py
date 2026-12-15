#Global Variables

x = "Awesome"
def myfunc():
    print("Learning python is " + x)
myfunc()

y = "Black"
def dogs():
    y = "White"
    print("This dog is " + y)
dogs()
print("This dog is " + y)

# Use the keyword "global" to create a variabel
#which is global to all inside and outside the function

z = "Essau"
def names():
    global z
    z = "Faiza"
names()
print("The person's name is " + z)

#Challenge
x = 5
y = "John"
print(type(x))