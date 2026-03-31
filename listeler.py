a=[10,20]
print(a*2)

a=[1,2,3]
b=a.copy()       # b, a'nin kopyasi------->COPY
print("a:",a)
print("b:",b)
print("*****")
a[0]=10
b[2]=500
print("a:",a)
print("b:",b)



isimler=["asel","batin","bulut"]
print(isimler)
isimler.append("ates")       #listenin sonuna eleman ekler----------->APPEND
print(isimler)
isimler.insert(2,"su")       #listenin ortasina eleman ekler------------>INSERT
print(isimler)
isimler1=['asel', 'batin', 'su', 'bulut', 'ates']
isimler1.remove("su")         #listeden eleman cikarir
print(isimler1)



isimler=['asel', 'batin', 'su', 'bulut','asel' ,'ates']
isim=input("kimi cikaralim?:")
if isim in isimler:
    isimler.remove(isim)
    print(isimler)


isimler1=['asel', 'batin', 'su', 'bulut','asel', 'ates']
while isim in isimler:
    isimler.remove(isim)
print(isimler)



isimler=['asel', 'batin', 'su', 'bulut','asel', 'ates']
del isimler[0]
print(isimler)


print("en bastaki kisi:", isimler[0])
print("bulut su pozisyonda:", isimler.index("bulut"))


######################################


asel_notlar=[70,75,80,85,90]
print("max:",max(asel_notlar))
print("min:",min(asel_notlar))
print("ortalama deger:",sum(asel_notlar)/len(asel_notlar))   #sum----------->degerlerin toplamini verir




isimler=['asel', 'batin', 'su', 'bulut','Batin','asel', 'ates']
isimler.sort()           #listeyi siralar------------>SORT---------->kucuktem buyuge
print(isimler)


isimler=['asel', 'batin', 'su', 'bulut','asel', 'ates']
isimler.reverse()         #listeyi tersine cevirir-------------->REVERSE--------->buyukten kucuge
print(isimler)

