class Moshin:
    def __init__(self,brend,Color,year,km,bak,benzin,engini):
        self.brend=brend
        self.color=Color
        self.year=year
        self.km=km
        self.bak=bak
        self.benzin=benzin
        self.engini=engini

    def baki(self):
        pass
    
    def benzintuldirish(self):
        pass

    def masofasi(self,kiri):
        if kiri<=self.benzin:
            print("Benzin yetarli")
        else:
            print(f"Benzin yetarli emas sizda {self.benzin}")

    def yoniqligi(self):
        if self.engini == False:
            print("Mashin uchiq (Mashina yoqildi)")
            self.engini = True
        

st1=Moshin("BMW","Green",2024,0,40,20,False)
st1.yoniqligi()
kiri=int(input("Yul masofasini kiritng"))
st1.masofasi(kiri)
# olish=int(input("Qancha benzin solasiz"))