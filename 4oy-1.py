# class Mashq:
#     def info(self):
#         print("Salom")

# st1=Mashq()
# st1.info()
# -----------------------------------------
# class Student:
#     def __init__(self,name,age,familiya,jinsi,yunalishi):
#         self.isim=name
#         self.yosh=age
#         self.kurs=1
#         self.familya=familiya
#         self.jins=jinsi
#         self.yunalish=yunalishi

#     def check_yosh(self):
#         if self.yosh>=20:
#             print(f"20 ma yoshdan balant {self.isim}")

#     def kur(self):
#         if self.kurs >=1:
#             print(f"1 kurs talabalar {self.isim}")

#     def jin(self):
#         if self.jins == "Erkak":
#             print(f"Erkaklar {self.isim}")

#     def kichik_yosh(self):
#         if self.yosh<20:
#             self.yosh+=44
#             print(f"20 yoshdan kichkinalar {self.isim} {self.yosh}")        

#     def info (self):
#         print(f"""Ism:{self.isim}
# """)
# st1=Student("Aziz",18,"Abdukarimov","Erkak","Kiber hafsizlik")
# st2=Student("Davlat",20,"Ikromjonov","Erkak","Avto enjeneriya")
# st3=Student("Akbar",22,"Qorjovov","Erkak","Vayeniy")
# st4=Student("Abror",19,"Qorjovov","Erkak","Vayeniy")
# st5=Student("Bahrom",18,"Qorjovov","Erkak","Vayeniy")
# st6=Student("Sanjar",18,"Qorjovov","Erkak","Vayeniy")
# st7=Student("Shahzoda",18,"Qorjovov","Ayol","Vayeniy")


# st1.check_yosh()
# st2.check_yosh()
# st3.check_yosh()
# st4.check_yosh()
# st5.check_yosh()
# st6.check_yosh()
# st7.check_yosh()

# st1.kur()
# st2.kur()
# st3.kur()
# st4.kur()
# st5.kur()
# st6.kur()
# st7.kur()

# st1.jin()
# st2.jin()
# st3.jin()
# st4.jin()
# st5.jin()
# st6.jin()
# st7.jin()

# st1.kichik_yosh()
# st2.kichik_yosh()
# st3.kichik_yosh()
# st4.kichik_yosh()
# st5.kichik_yosh()
# st6.kichik_yosh()
# st7.kichik_yosh()
# --------------------------------------------------
# class Talaba:
#     def __init__(self,name,baho):
#         self.isim=name
#         self.baho=baho
    
#     def kambaho(self):
#         if (st1.baho<st2.baho and st1.baho<st3.baho or st2.baho<st3.baho):
#             print(f"Qolganlarga qaraganda kamroq bal {self.isim}da") 
#         else:
#             print(f"Qolganlarga qaraganda kamroq bal {st3.isim}da")
# st1=Talaba("Aziz",94)
# st2=Talaba("Davlat",95)
# st3=Talaba("Akbar",100)

# st1.kambaho()
# ---------------------------------------------------
class Bino:
    def __init__(self,rang,balandlig):
        self.rangi=rang
        self.baland=balandlig

    def info (self):
        print(f"""
Rang: {self.rangi}
Balandligi: {self.baland}""")
        
lst=[]

for i in range(5):
    lst.append(Bino(input("R: "), int (input("B: "))))
for i in lst:
    if i.baland>50:
        i.info()