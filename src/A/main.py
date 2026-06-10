criatura = input()

vogais = sum(1 for c in criatura if c.lower() in "aeiou")

resto = vogais % 3

if resto == 0:
    print("frasco 0")
elif resto == 1:
    print("frasco 1")
else:
    print("frasco 2")
