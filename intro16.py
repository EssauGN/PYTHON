# Negative indexing
thislist = ["Apple", "Banana", "Orange", "Mango", "Cherry"]
print(thislist[-1])
print(thislist[2:5])
print(thislist[:3]) #Starts at the first element
print(thislist[2:]) # Goes to the end
print(thislist[-4:-1])

if 'Apple' in thislist:
    print("Yes, it is present there")
    
thislist[1:3] = ["Lemon", "Watermelon"]
print(thislist)

thislist.insert(2, "Pineapple")
print(thislist) 