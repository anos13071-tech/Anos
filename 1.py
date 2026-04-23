# yil=int(input("Tug'ilgan yilizdi kiriting"))
# oy=int(input("Tug'ilgan oyizdi kiriting"))
# print(f"{yil}-{oy}!!!")

# son=int(input("3 honali son kiriting"))
# a=son%10
# b=son//10%10
# c=son//100

# j=a+b+c
# print(j*j*j)



# son=int(input("2 honali son kiriting: "))
# a=son%10
# b=son//10
# print(a,b,sep="")


# son=int(input("Son kiriting"))
# son2=int(input("Son kiriting"))

# a=(son+son2)//2
# print(a)

# isim=input("Ismizdi kiriting: ")
# familiya=input("Familiyani kiriting")

# print(isim,familiya,sep=" ")



# son=int(input("Son kiriting"))
# son2=int(input("Son kiriting"))
# qushuv=son+son2
# ayiruv=son-son2
# kupaytma=son*son2
# buluv=son//son2
# print("Qushuv: ",qushuv)
# print("Ayiruv: ",ayiruv)
# print("Kupaytiruv: ",kupaytma)
# print("Buluv: ",buluv)


# yil=int(input("Tug'ilgan yilizdi kiriting"))
# print(2026-yil)

# harf = input("Kichik harf kiriting: ")
# nech = ord(harf) - ord('a') + 1
# print(nech)

# yil=int(input("tu'ilgan yilizdi kiriting"))
# oy=int(input("oy")) 
# kun=int(input("kun"))

# yil2=int(input("tu'ilgan yilizdi kiriting"))
# oy2=int(input("oy")) 
# kun2=int(input("kun"))

# print(f"1-chi{yil2}-{kun2}-{oy2}")
# print(f"2-chi{yil}-{kun}-{oy}")

# harf = input("Harf kiriting: ")
# katta = chr(ord(harf) - 32)
# print(katta)

# harf = input("Harf kiriting: ")
# natija = chr(ord(harf) + 1)
# print(natija)

# matn = input("So'z kiriting: ")
# uzunlik = len(matn)
# natija = uzunlik ** 3
# print(natija)

# ---------------------------

import random
son = random.randint(1, 10)
while True:
    taxmin = int(input("Karochi son kiriting 1 dan toooo 10 gacha"))
    if taxmin == son:
        print("Qoyil Vanga ekansiz!")
        break
    else:
        print("Topolmadiz vangadey uylang")
# 5-----------------------------------------
# son=int(input("Son kiriting"))
# a=son%10
# b=son//10%10
# c=son//100
# print(a,b,c,sep="")
# --------------------------
# soz = input("Qisqasi suz kiriting ")
# if soz == soz[::-1]:
#     print("Bu suz usha")
# else:
#     print("Bu suz valindrom emas")
# -------------------------------------
# son=int(input("Son kiriting"))
# son2=int(input("Son kiriting"))
# qushuv=son+son2
# ayiruv=son-son2
# kupaytma=son*son2
# buluv=son//son2
# print("Qushuv: ",qushuv)
# print("Ayiruv: ",ayiruv)
# print("Kupaytiruv: ",kupaytma)
# print("Buluv: ",buluv)
# ---------------------------------
# son=int(input("3 honali son kiriting"))
# a=son%10
# b=son//10%10
# c=son//100

# j=a+b+c
# print(j)
# ---------------------------
# son=int(input("Son kiriting"))
# if son%2==0:
#     print("Juft son")
# else:
#     print("Toq son")
# ---------------------------
# numbers = [10, 22, 35, 47, 50,90,800]
# user_num = int(input("Son kiriting: "))
# closest = numbers[0]
# min_diff = abs(user_num - numbers[0])

# for n in numbers:
#     diff = abs(user_num - n)
#     if diff < min_diff:
#         min_diff = diff
#         closest = n

# print(f"Eng yaqin son: {closest}")
# ----------------------------
# paroli = "admin123"
# urunush=3
# while  urunush>0:
#     parol = input("Karochi kridit olmoqchi busayiz parolizdi eslang ")
#     if parol == paroli:
#         print("Yomayo topdizu")
#         break
#     else:
#         print("E topolmading")
# --------------------------------------
# royxat = [1,2,2,3,3,3,4]
# kup = royxat[0]
# kata = 0
# for i in royxat:
#     if royxat.count(i) >kup:
#         kata=royxat.count(i)
#         kup=i
# print( kup)
# -------------------------------------------
# import random
# royxat=[]
# i=0
# while i<5:
#     royxat.append(random.randint(1, 10))
#     i += 1

# son = int(input("Son kiriting: "))
# if son in royxat:
#     print("Tobtiz")
# else:
#     print("Topolmadiz")
# Foydalanuvchidan ma'lumotlarni so'raymiz

film = input("Film nomini kiriting: ")
yosh = int(input("Yoshingizni kiriting: "))

# Tavsiya berish
if yosh < 12:
    janr = "Animatsiya yoki Oila"
elif 12 <= yosh <= 18:
    janr = "Action yoki Sarguzasht"
elif 18 < yosh <= 60:
    janr = "Drama yoki Komediya"
else:
    janr = "Dokumental yoki Klassik"

# Natijani chiqarish
print(f"{yosh} yoshli foydalanuvchi uchun {janr} filmlarini tavsiya qilamiz!")



# Mahsulot narxlarini foydalanuvchidan olish
narxlar = []

for i in range(1, 4):
    narx = float(input(f"Mahsulot {i} narxi: "))
    narxlar.append(narx)

# Jami narxni hisoblash
jami = sum(narxlar)

# Chegirma foizini aniqlash
if jami > 500:
    chegirma = 20
elif jami > 200:
    chegirma = 15
elif jami > 100:
    chegirma = 10
else:
    chegirma = 0

# Yakuniy narxni hisoblash
yakuniy_narx = jami * (1 - chegirma / 100)

# Natijalarni chiqarish
print(f"\nJami narx: ${jami}")
if chegirma > 0:
    print(f"Chegirma: {chegirma}%")
else:
    print("Chegirma yo'q")
print(f"Yakuniy narx: ${yakuniy_narx}")


while True:
    temp = input("Harorat Selsiyda (yoki 'exit' chiqish uchun): ")

    # Chiqish sharti
    if temp.lower() == "exit":
        print("Dastur yakunlandi.")
        break

    # Selsiyni float ga aylantirish
    try:
        celsius = float(temp)
    except ValueError:
        print("Iltimos, son kiriting yoki 'exit' deb yozing.")
        continue

    # Farengeytga aylantirish
    fahrenheit = celsius * 9/5 + 32

    # Haroratni baholash
    if fahrenheit < 32:
        status = "Muzlash!"
    elif fahrenheit > 85:
        status = "Issiq!"
    else:
        status = "Yaxshi kun!"

    # Natijani chiqarish
    print(f"{celsius}°C = {fahrenheit:.0f}°F. {status}")




    # Asosiy narx
asosiy_narx = 15.0

# Foydalanuvchidan ma'lumotlarni olish
yosh = int(input("Yosh: "))
obuna_yil = int(input("Obunada bo'lish yillari: "))

# Chegirma foizlarini saqlash
chegirma_yosh = 0
chegirma_obuna = 0

# Yosh bo'yicha chegirma
if yosh > 50:
    chegirma_yosh = 20

# Obuna davomiyligi bo'yicha chegirma
if obuna_yil > 5:
    chegirma_obuna = 15
elif obuna_yil > 3:
    chegirma_obuna = 10

# Chegirmalarni ketma-ket qo‘llash
yakuniy_narx = asosiy_narx * (1 - chegirma_yosh/100)
yakuniy_narx *= (1 - chegirma_obuna/100)

# Natijalarni chiqarish
print(f"\nAsosiy narx: ${asosiy_narx}")
if chegirma_yosh > 0:
    print(f"Yosh bo'yicha chegirma: {chegirma_yosh}%")
if chegirma_obuna > 0:
    print(f"Obuna davomiyligi bo'yicha chegirma: {chegirma_obuna}%")
print(f"Yakuniy narx: ${yakuniy_narx:.2f}")