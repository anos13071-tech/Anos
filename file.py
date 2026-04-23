f = open("Vazifa.txt", encoding="utf-8")
Davlat = {}

for i in f.read().split("\n"):
    i = i.split(",")

    if i[-1] in Davlat:
        Davlat[i[-1]] += 1
    else:
        Davlat[i[-1]] = 1

print(Davlat)

# visa={}
# for i in f.read().split("/n"):
#     i=i.split(",")
#     if i[1] i in  :