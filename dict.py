# # ### 1. None tushunchasi

# x=None

# # ❓ Savol:

# # - `type(x)` nima chiqadi?nonetype
# # - `x == None` natijasi nima?true
# print(type(x))
# print(x==None)
# # ### 2. get() vs []

# car= {"brand":"BMW","year":2021}

# # ❓ Savol:
# print(car['model'])
# print(car.get("model"))
# # - `car["model"]` nima qiladi?xato
# # - `car.get("model")` nima qaytaradi?none


# # ### 3. keys(), values(), items()

# car= {"brand":"BMW","year":2021}
# print(car.values())
# print(car.keys())
# print(car.items())
# # ❓ Savol:

# # - Barcha keylarni chiqar
# # - Barcha value-larni chiqar
# # - `(key, value)` ko‘rinishda chiqar


# # ### 4. update()

# car= {"brand":"BMW","year":2021}
# car.update({'year':2020,"color": "black" })

# print(car)
# # ❓ Vazifa:

# # - year ni 2020 ga o‘zgartir
# # - yangi key `"color": "black"` qo‘sh


# # ### 5. pop()

# car= {"brand":"BMW","year":2021}

# # ❓ Vazifa:
# car.pop("year")
# # - `"year"` ni o‘chir
# # - natijani chiqar
# print(car)


# # # 🟡 MEDIUM LEVEL

# # ### 6. popitem()

# data= {"a":1,"b":2,"c":3}
# a=data.popitem()
# print(a)
# # ❓ Savol:

# # - `popitem()` chaqirilganda nima o‘chadi? oxiridagi element
# # - natija qanday bo‘ladi?


# # ### 7. del va clear

# data= {"name":"Ali","age":20}

# # ❓ Vazifa:

# # - `del` bilan `"age"` ni o‘chir
# # - `clear()` bilan dict ni bo‘shat
# del data["age"]
# data.clear()
# print(data)

# ### 8. for loop (keys)

car= {"brand":"BMW","year":2021}

# ❓ Vazifa:

# - faqat keylarni chiqar (`for` bilan)
for i in car:
    print(i,sep=" ")
# ### 9. for loop (values)

for i in car.values():
    print(i,sep=" ")
# ❓ Vazifa:

# - faqat value-larni chiqar


# ### 10. for loop (items)

# ❓ Vazifa:

# - quyidagicha chiqar:

# brand = BMW
# year = 2021

for i,j in car.items():
    print(i,'=',j, sep=" ")
# # ### 11. copy()

# a= {"x":1,"y":2}

# b=a.copy()

# a["x"] = 3
# print(a,b)

# ❓ Savol:

# - `a` ni o‘zgartirsak `b` o‘zgaradimi? yoq


# ### 12. dict() yaratish

# ❓ Vazifa:

# - `dict()` yordamida quyidagi dict ni yarat:
s= dict(name="Ali", age=20)

print(s)
# {"name":"Ali","age":20}



# # 🔴 HARD LEVEL

# ### 13. Nested dict (asosiy)

student= {
"name":"Ali",
"marks": {
"math":90,
"english":85
    }
}
print(student['marks']["math"])

# ❓ Savol:

# - math bahoni chiqar


# ### 14. Nested dict (update)

# ❓ Vazifa:

# - english bahoni 95 ga o‘zgartir
student['marks']["english"]=95
print(student)

# ### 15. Nested dict (loop)

# ❓ Vazifa:

# - barcha fanlar va baholarni chiqar:

# math: 90
# english: 85
for i , j in student["marks"].items():
    print(i, ":" , j)
                       

# # ### 16. get() bilan nested

# # ❓ Vazifa:

# # - `"science"` yo‘q bo‘lsa xatolik bermasdan olish
# print(student.get('science'))

# # ### 17. Real problem (mini project)

# users= {
# "user1": {"name":"Ali","age":20},
# "user2": {"name":"Vali","age":22}
# }
# users.update({"user3":{"name":"Sami","age":25}})
# # ❓ Vazifalar:
# for i in users.values():
#     print(i['name'])
# for i in users.values():
#     print(i['age'])
# # - barcha user nomlarini chiqar
# # - faqat age larni chiqar
# # - user3 qo‘sh:

# # {"name":"Sami","age":25}

# print(users)
# ### 18. Advanced thinking

# ❓ Savol:

# - qachon `get()` ishlatish yaxshiroq? xatolik bermaydi 
# - qachon `[]` ishlatish kerak? xatolik beradi