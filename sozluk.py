notlar = {'Ali': 85, 'Ayse': 90, 'Mehmet': 70}
isim=input("isim:")

if isim in notlar:
    print(f"{isim} adlı öğrencinin notu: {notlar[isim]}")
else:
    print("ogrenci bulunamadi")