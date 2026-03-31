import random
def bilg_sec_uret():
    n=random.randint(1,3)
    if n==1:
        return "tas"
    elif n==2:
        return "kagit"
    else:
        return "makas"
    
kullanici_skor=0
bilg_skor=0

while True:
    kullanici_sec=input("tas?/ kagit?/ makas?=")
    bilg_sec=bilg_sec_uret()
    print("bilgisayar:", bilg_sec)

    if bilg_sec==kullanici_sec:
        print("berabere")
    elif bilg_sec=="tas" and kullanici_sec=="kagit":
        kullanici_skor+=1
    elif bilg_sec=="kagit" and kullanici_sec=="makas":
        kullanici_skor+=1
    elif bilg_sec=="makas" and kullanici_sec=="tas":
        kullanici_skor+=1
    else:
        bilg_skor+=1
    
    print("siz:",kullanici_skor,"bilgisayar", bilg_skor)

    if kullanici_skor==3 or bilg_skor==3:
        break

if bilg_skor>kullanici_skor:
        print("kaybettiniz")
    
else:
        print("kazandiniz")