# Arithmetic operators
x = 15
y = 4
print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(x % y)
print(x ** y)
print(x // y)

# Assignment operators
# Ternary operators(The ternary operator 
# allows you to assign one value
# if a condition is true,
# and another if it is false:)
num = int(input("Enter a day number:"))
if 5 < num <= 7:
    x = "WEEKEND!"
    
elif num == 5:
    x = "Friday"
    
elif num == 4:
  x = "Thursday"
  
elif num == 3:
   x = "WEdnesday"
   
elif num == 2:
   x = "Tuesday"
   
elif num == 1:
   x = "Monday"
    
else:
    x = "Invalid day!"
print(x)
    