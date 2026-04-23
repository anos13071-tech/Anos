import json

# f = open("Mashq.txt")
# lst = json.load(f)
# f.close()
# f=open("Mashq.txt","w")

# for i in lst[:]:
#     if "Matematika" in i["subjects"]:
#         print(i)

# json.dump(lst,f,indent=4)
# f.close()



# f=open("Mashq.json","w")

# lst=[]

# for i in range (int(input("Qancha shahar aholi sonini kiritasiz"))):
#     dct={"nomi":input("nomi:"),
#         "soni":int(input("Aholi soni: "))}
#     lst.append(dct)

# a=max(lst,key=lambda x: x["soni"])

# json.dump(lst,f,indent=4)
# print(f"Kup aholiliy shahar {a}")
# f.close()
# f = open("Mashq.json")
# lst = json.load(f)
# f.close()
# f=open("Mashq.json","w")
# for i in lst [:]:
#     if i["price"] >500 and i["price"]<1000:
#         print(f"ID:{i["id"]} Materiali{i["material"]}")
# json.dump(lst,f,indent=4)
# f.close()
# ----------------------------------------------------
# f=open("Mashq.json")
# lst=json.load(f)

# for i in lst["branches"]:
#     print(i["name"])

# f.close()

# f=open("Mashq.json")
# lst=json.load(f)

# for i in lst ["branches"]:
#     print(i["teachers"],i["students"])
# f.close()
# ------------------------------------
# f=open("Mashq.json")
# lst=json.load(f)
# ma=input("Material kiriting: ")
# for i in lst:
#     # if i["material"]==ma and i["is_available"]:
#     #     print(i["price"])
#     if i["material"]==ma:
#         if i["is_available"]==True:
#             print(i)
# f.close()
# -----------------------------------
f=open("Mashq.json")
lst=json.load(f)
for i in lst:
    if i["is_available"]==False and i["price"]<1000:
        print(i["material"])

f.close()