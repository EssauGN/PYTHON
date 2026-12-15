# Comparison operators
x = 5
print(1 < x < 10)

# Python Logical operators
print(x > 0 and x < 10)
print(x < 5 or x > 10)

# Reverse the result with not
print(not(x > 3 and x < 10))

# Identity operators
#The is operator returns True 
# if both variables point to the same object:
x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is z)
print(x is y)
print(x == y)
print(x is not y)

#Difference Between is and ==
#is - Checks if both variables point to the same object in memory
#== - Checks if the values of both variables are equal
#Example
x = [1, 2, 3]
y = [1, 2, 3]

print(x == y)
print(x is y)

# Membership operators