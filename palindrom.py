def palindrom(s):
    return s==s[::-1]
s=input("kelime:")
print(palindrom(s))