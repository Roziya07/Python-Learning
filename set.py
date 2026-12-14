# # ## 🟢 Easy — 7 ta
# # ### 1. Takrorlangan sonlarni olib tashlash
# # Berilgan listdagi takrorlangan elementlarni olib tashlab, `set` yordamida natijani chiqaring.

# numbers= [1,2,2,3,4,4,5,5,5]
# print(set(numbers))


# # **Natija:**
# # {1, 2, 3, 4, 5}

# # ### 2. Setga element qo‘shish
# # Quyidagi setga `10` sonini qo‘shing.

# numbers= {1,2,3,4,5}
# numbers.add(10)
# print(numbers)

# # ### 3. Elementni o‘chirish
# # Quyidagi setdan `3` va `5` elementlarini o‘chiring.
# numbers= {1,2,3,4,5}

# numbers.discard(3)
# numbers.discard(5)
# print(numbers)

# # ### 4. Set uzunligini topish
# # Berilgan setda nechta element borligini aniqlang.
# numbers= {10,20,30,40,50}
# print(len(numbers))
# # ### 5. Element mavjudligini tekshirish

# # Foydalanuvchidan son oling va u set ichida bor yoki yo‘qligini aniqlang.

# numbers= {2,4,6,8,10}
# a=int(input())
# print(a in numbers)


# # ### 6. Ikki setni birlashtirish
# # Quyidagi ikkita setni birlashtiring.
# a= {1,2,3}
# b= {4,5,6}

# print(a.union(b))
# # **Natija:**
# # {1, 2, 3, 4, 5, 6}

# # ### 7. Setni listga aylantirish
# # Berilgan setni listga aylantiring.
# numbers= {10,20,30,40}
# print(list(numbers))

# # # 🟡 Medium — 7 ta
# # ### 8. Umumiy elementlarni topish
# # Ikki setda ham mavjud bo‘lgan elementlarni toping.

# a= {1,2,3,4,5}
# b= {4,5,6,7,8}
# print(a.intersection(b))
# # **Natija:**
# # {4, 5}

# # ### 9. Faqat birinchi setdagi elementlar
# # `a` setda bor, lekin `b` setda yo‘q elementlarni toping.

# a= {1,2,3,4,5}
# b= {4,5,6,7}
# print(a.difference(b))

# # ### 10. Faqat bittasida mavjud elementlar
# # Ikki setdan faqat bittasida mavjud bo‘lgan elementlarni toping.

# a= {1,2,3,4}
# b= {3,4,5,6}
# print(a.symmetric_difference(b))
# # **Natija:**
# # {1, 2, 5, 6}

# # ### 11. Umumiy elementlar soni
# # Ikki setning umumiy elementlari nechta ekanini toping.

# a= {10,20,30,40,50}
# b= {30,40,50,60,70}
# print(len(a.intersection(b)))


# # ### 12. Takrorlangan so‘zlarni topish
# # Berilgan gapdagi takrorlangan so‘zlarni toping.
# text="python is easy and python is very useful"

# a=set()

# m=text.split()
# for i in set(m):
#     if m.count(i)>1:
#         a.add(i)
# print(a)
        

# # **Natija taxminan:**
# # {"python", "is"}

# # ### 13. Ikki guruhdagi umumiy o‘quvchilar
# # Ikki guruhdagi o‘quvchilar berilgan. Ikkala guruhda ham bor o‘quvchilarni toping.
# group_a= {"Ali","Vali","Hasan","Husan"}
# group_b= {"Hasan","Husan","Sardor","Jasur"}
# print(group_a.intersection(group_b))
# # ### 14. Setlar tengligini tekshirish
# # Ikki set bir xil elementlardan tashkil topganligini tekshiring.

# a= {1,2,3,4}
# b= {4,3,2,1}
# print(a==b)
# # `True` yoki `False` chiqaring.

# # # 🔴 Hard — 6 ta

# # ### 15. Uchta setdagi umumiy elementlar
# # Uchta setda ham mavjud bo‘lgan elementlarni toping.

# a= {1,2,3,4,5,6}
# b= {3,4,5,7,8}
# c= {2,3,4,5,9}
# print(a.intersection(b,c))
# # **Natija:**
# # {3, 4, 5}

# # ### 16. Eng ko‘p uchragan elementlarni topish
# # List berilgan:
# numbers= [1,2,3,2,4,1,2,5,3,2,6]
# a=set()
# for i in set(numbers):
#     if numbers.count(i)>1:
#         a.add(i)

# print(a)
# # Qaysi elementlar bir necha marta takrorlanganini `set` yordamida aniqlang.
# # **Natija:**
# # {1, 2, 3}

# # ### 17. Ikki listning umumiy elementlari
# # Ikkita list berilgan. Ularning takrorlanmagan umumiy elementlarini toping.
# a= [1,2,2,3,4,5,5]
# b= [3,3,4,6,7,5]
# print(set(a).intersection(set(b)))

# # **Natija:**
# # {3, 4, 5}

# # ### 18. Barcha fanlarni o‘qiydigan talabalar
# # Talabalar qaysi fanlarni o‘qishi berilgan:
# python= {"Ali","Vali","Hasan","Sardor"} 
# java= {"Vali","Hasan","Jasur"} 
# sql= {"Hasan","Sardor","Jasur"}
# print(python.intersection(java,sql))
# # **Vazifa:**
# # Barcha **3 ta fanni ham** o‘qiydigan talabani toping.
# # **Natija:**
# # {"Hasan"}

# ### 19. Faqat bitta fanga qatnashadiganlar

# Yuqoridagi kabi 3 ta guruh berilgan.

# **Vazifa:** faqat **bitta fan**ga qatnashadigan talabalarni toping.

# Masalan:

python= {"Ali","Vali","Hasan"}
java= {"Vali","Jasur", "Lola"}
sql= {"Hasan","Jasur"}

print(python.symmetric_difference(java).symmetric_difference(sql))
# **Natija:**

# {"Ali"}

# ### 20. Eng murakkab — noyob so‘zlar

# Matn berilgan:

text="""Python is easy.
Python is powerful.
Python is easy to learn.
Programming is powerful."""

# **Vazifa:**

# 1. Barcha so‘zlarni ajrating.

# for i in text.split("\n"): 
#     for j in i.split(" "):
#         print(j)
# 2. Takrorlangan so‘zlarni olib tashlang.
a = set()
for i in text.split("\n"): 
   for j in i.lower().replace(".","").split():
       a.add(j)
print(a)
print(len(a))

# 3. Nechta **noyob so‘z** borligini toping.
# 4. Noyob so‘zlarning o‘zini chiqaring.

# Masalan:

# python
# is
# easy
# powerful
# to
# learn
# programming