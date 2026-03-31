a=100 #global scope
def f1():
    #local scope
    #global a
    a=0
f1()
print(a)
