# film = input("Film nomini kiriting: ")
# yosh = int(input("Yoshingizni kiriting: "))

# if yosh < 12:
#     janr = "Animatsiya yoki Oila"
# elif 12 <= yosh <= 18:
#     janr = "Action yoki Sarguzasht"
# elif 18 < yosh <= 60:
#     janr = "Drama yoki Komediya"
# else:
#     janr = "Dokumental yoki Klassik"

# print(f"{yosh} yoshli foydalanuvchi uchun {janr} filmlarini tavsiya qilamiz!")



# narxlar = []

# for i in range(1, 4):
#     narx = float(input(f"Mahsulot {i} narxi: "))
#     narxlar.append(narx)


# jami = sum(narxlar)

# if jami > 500:
#     chegirma = 20
# elif jami > 200:
#     chegirma = 15
# elif jami > 100:
#     chegirma = 10
# else:
#     chegirma = 0

# yakuniy_narx = jami * (1 - chegirma / 100)

# print(f"\nJami narx: ${jami}")
# if chegirma > 0:
#     print(f"Chegirma: {chegirma}%")
# else:
#     print("Chegirma yo'q")
# print(f"Yakuniy narx: ${yakuniy_narx}")



# while True:
#     temp = input("Harorat Selsiyda (yoki 'exit' chiqish uchun): ")

#     if temp.lower() == "exit":
#         print("Dastur yakunlandi.")
#         break

#     try:
#         celsius = float(temp)
#     except ValueError:
#         print("Iltimos, son kiriting yoki 'exit' deb yozing.")
#         continue

#     fahrenheit = celsius * 9/5 + 32

#     if fahrenheit < 32:
#         status = "Muzlash!"
#     elif fahrenheit > 85:
#         status = "Issiq!"
#     else:
#         status = "Yaxshi kun!"

#     print(f"{celsius}°C = {fahrenheit:.0f}°F. {status}")





# asosiy_narx = 15.0

# yosh = int(input("Yosh: "))
# obuna_yil = int(input("Obunada bo'lish yillari: "))

# chegirma_yosh = 0
# chegirma_obuna = 0

# if yosh > 50:
#     chegirma_yosh = 20


# if obuna_yil > 5:
#     chegirma_obuna = 15
# elif obuna_yil > 3:
#     chegirma_obuna = 10

# yakuniy_narx = asosiy_narx * (1 - chegirma_yosh/100)
# yakuniy_narx *= (1 - chegirma_obuna/100)

# print(f"\nAsosiy narx: ${asosiy_narx}")
# if chegirma_yosh > 0:
#     print(f"Yosh bo'yicha chegirma: {chegirma_yosh}%")
# if chegirma_obuna > 0:
#     print(f"Obuna davomiyligi bo'yicha chegirma: {chegirma_obuna}%")
# print(f"Yakuniy narx: ${yakuniy_narx:.2f}")


