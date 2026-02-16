import random

karakterler = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

şifre_uzunlugu = int(input("Şifre uzunluğunu giriniz: "))

şifre = ""
for i in range(şifre_uzunlugu):
    şifre += random.choice(karakterler)

print("Oluşturulan şifre:", şifre)
