def fn1():
    print("merhaba")
fn1()


def dikdortgenbas():
    for i in range(5):
        for k in range(7):
            print("*",end="")
        print()
dikdortgenbas()


import random
n=random.randint(0,100)
print(n)


def f2(a,b,c):
    if c==0:
        return "sifir ile bolme yapamazsiniz"
    else:
        return a*b/c
sonuc=f2(5,6,3)
print(sonuc)


def f3():
    return 5,True,3.5,"python"
sonuc=f3()
print(sonuc)