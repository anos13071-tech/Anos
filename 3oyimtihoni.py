# sana="23 yanvar 2008".split(" ")
# kun=sana[0]
# oy=sana[1]
# yil=sana[2]

# oylar= {
#     "yanvar":"01",
#     "fevral":"02",
#     "mart":"03",
#     "aprel":"04",
#     "may":"05",
#     "iyun":"06",
#     "iyul":"07",
#     "avgust":"08",
#     "sentabir":"09",
#     "oktabir":"10",
#     "noyabir":"11",
#     "dekabir":"12",
# }
# print(f"{kun},{oylar[oy]},{yil[2:]}")
# ------------------------------
# sonlar=1,2,4,89,4,5,2,1
# jai=set(sonlar)
# jami=0
# hisoblash=0
# for i in jai:
#     jami+=1
#     hisoblash+=i
# print(hisoblash//jami)
# -----------------------------
# pradukt={
#     "olma":12000,
#     "banan":18000,
#     "shaftoli":15000,
#     "uzum":20000
# }
# maqsulot=input("Maqsulot nomini kiriting: ")
# jami=int(input("Qancha olasiz: "))
# if maqsulot in pradukt:
#     print(pradukt[maqsulot]*jami )
# else:
#     print("Bunaqaa Maqsulot yuq")
# ---------------------------------------------
# matin=input("Matin kiriting").split(" ")
# uzun=max(matin,key=len)
# print(f"eng uzuni: {uzun}")
# sara=matin
# sara.sort()
# print(sara)
# --------------------------------------------
# grades = {
#     "Ali": 85,
#     "Vali": 78,
#     "Hasan": 90
# }
# na=input("Isim kiriting")
# for i in grades:
#     if na == i:
#         print(grades[na])
#         break
#     else:
#         print("Bunaqa talaba yuq")
# ----------------------------------------------
# cart = {
#     "olma": 3,
#     "banan": 5,
#     "uzum": 2
# }
# print(cart["olma"]+cart["banan"]+cart["uzum"])
# -----------------------------------------------------
# store = {
#     "olma": 5000,
#     "banan": 7000
# }
# yan=input("Maqsulot nomini kiritng")
# nar=int(input("Narhini kiriting"))
# if yan in store:
#     print("Bunaqa mahsulot bor ")
# else:
#     store[yan]=nar
# print(store)
# ----------------------------------------------
# employees = {
#     "101": "Ali",
#     "102": "Bobur",
#     "103": "Madina"
# }
# nar=input("Id kiriting ")

# if nar in employees:
#     del employees[nar]
#     print("Hodim kuchaydi")
# else:
#     print("Nunaqa hodim juq")
# print(employees)
# -----------------------------------------
# d1 = {"olma": 5000, "banan": 7000}
# d2 = {"shaftoli": 8000, "olcha": 10000}

# jam = d1 | d2   


# print(jam)
