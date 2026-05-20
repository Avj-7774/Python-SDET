# memory management
a = [1,2] # list 1,2 having two references
b = a
del a

#garbage collection
x = 100
del x # this process is called garbage collection

p = 200
print(id(p))