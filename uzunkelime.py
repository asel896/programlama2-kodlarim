def en_uzun_kelime(metin):
    kelimeler=metin.split()
    return max(kelimeler,key=len)

metin=input("cumle:")
print("En uzun kelime:", en_uzun_kelime(metin))
