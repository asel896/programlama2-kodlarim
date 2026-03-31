import random
def bilg_sec_uret():
    n=random.randint(1,3)
    if n==1:
        return "tas"
    elif n==2:
        return "kagit"
    else:
        return "makas"
    
def hileli_bilg_sec_uret(kullanici_sec):
     if kullanici_sec=="tas":
          return "kagit"
     elif kullanici_sec=="kagit":
          return "makas"
     else:
          return "tas"
          
kullanici_skor=0
bilg_skor=0

while True:
    kullanici_sec=input("tas?/ kagit?/ makas?=")
    n=random.randint(1,2)
    if n==1:
         bilg_sec=bilg_sec_uret()
    else:
         bilg_sec=hileli_bilg_sec_uret(kullanici_sec)
    print("bilgisayar:",bilg_sec)
         
    #bilg_sec=bilg_sec_uret()
    bilg_sec=hileli_bilg_sec_uret(kullanici_sec)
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