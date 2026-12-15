#Slicing Strings
b = "Faiza is my girl"
print(b[2:5])
print(b[:5])
print(b[1:])
print(b[:])

#Negative indexing
c = "World!"
print(c[-5:-2])

# Modify Strings
#1.Upper case
m = "essau gidion"
print(m.upper())

#2.Lower case
n = "NYAMWELU MGUTHA"
print(n.lower())

#3.White space
q = " ball balance "
print(q.strip())

# Replace 
print(q.replace("b", "B"))

t = "Hi!, World"
print(t.split(","))