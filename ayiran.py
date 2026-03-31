def sayilari_ayir(sayilar):
    cift=0
    tek=0

    for i in sayilar:
        if i%2==0:
            cift+=1
        else:
            tek+=1
        
    print("Çift sayı adedi:", cift)
    print("Tek sayı adedi:", tek)

girdi=input("sayilar:")  
sayilar=map(int,girdi.split())
print(sayilari_ayir(sayilar))