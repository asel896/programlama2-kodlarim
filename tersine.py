def ters_cevir(liste):
    return liste[::-1]
liste=[]
n=int(input("kac oge eklemek istersiniz:"))

for i in range(n):
    eleman = input(f"{i+1}. öğeyi girin: ")
    liste.append(eleman)

ters_liste = ters_cevir(liste)   
print("Ters çevrilmiş liste:", ters_liste)