# # ### 1. Faylga yozish

# # Foydalanuvchi kiritgan ismni `names.txt` ga yoz.
# a=input("Ismni kiriting: ")
# with open("names.txt", "w") as f:
#     f.write(a)
# # ### 2. Faylni o‘qish

# # `names.txt` faylidagi barcha ma’lumotni ekranga chiqar.
# with open("names.txt", "r") as f:
#     print(f.read())
   
# # ### 3. Bitta qator yozish

# # Faylga “Hello World” matnini yoz.
# with open("text.txt", "w") as f:
#     f.write("Hello World")

# # ### 4. Fayl mavjudligini tekshirish

# # Fayl bor yoki yo‘qligini tekshir.
# import os

# if os.path.exists("text.txt"):
#     print("Fayl bor")
# else:
#     print("Fayl yoq")
# # ### 5. Bo‘sh fayl yaratish

# # `empty.txt` fayl yarat.
# with open("empty.txt", "w") as f:
#     pass
# # ### 6. 3 ta satr yozish
# with open("text.txt", "w") as f:
#     for i in range(3):
#         soz = input("So'z kiriting: ")
#         f.write(f"{soz}\n")
# # Foydalanuvchidan 3 ta so‘z olib faylga yoz.

# # ### 7. Faylni to‘liq o‘qish

# # `text.txt` ni to‘liq o‘qib chiq.
# with open("text.txt", "r") as f:
#     print(f.read())
# # ### 8. Qatorlar soni

# # Fayldagi qatorlar sonini chiqar.
# with open("text.txt", "r") as f:
#     q = f.readlines()

# print(len(q))
# # ### 9. Faylga qo‘shish (append)

# # Yangi matnni fayl oxiriga qo‘sh.
# l= input()

# with open("text.txt", "a") as f:
#     f.write(f"{l}")
# # ### 10. Faylni tozalash

# # Fayl ichidagi barcha ma’lumotni o‘chir.

# # ---
# # with open("text.txt", "w") as f:
# #     pass

# # # 📄 TXT — 10 MEDIUM

# # ### 1. So‘zlar soni

# # Fayldagi barcha so‘zlar sonini hisobla.
# # with open("text.txt", "r") as f:
# #    print(len(f.read().split()))
# # # ### 2. Eng uzun so‘z

# # Fayldagi eng uzun so‘zni top.
# with open("text.txt", "r") as f:
#    l=f.read()
   
# m=l.split()

# mx=max(m,key=len)

# print(mx)



# # ### 3. Qidiruv

# # Fayldan berilgan so‘zni top va nechta marta kelganini chiqar.
# with open("text.txt", "r") as f:
#    l=f.read()
#    m=l.count("lola")

# print(m)


# # ### 4. ERROR hisoblash

# # log.txt ichida “ERROR” nechta ekanini san.
# with open("log.txt", "r") as f:
#    l=f.read()
#    m=l.count("ERROR")

# print(m)
# # ### 5. Faylni teskari o‘qish

# # Fayldagi qatorlarni teskari tartibda chiqar.
# with open("text.txt", "r") as f:
#    for i in reversed(f.readlines()):
#     print(i)
   

# # ### 6. Palindrom so‘zlar

# # Fayldagi palindrom so‘zlarni top.
# with open("text.txt", "r") as f:
#    m=f.read().split()
#    for i in m:
#        if i==i[::-1]:
#            print(i)
       
# # ### 7. Harf hisoblash

# Fayldagi har bir harf nechta kelganini hisobla.
with open("text.txt", "r") as f:
   text = f.read()
   print(text)

   c = dict()
   for i in text:
    c[i] = text.count(i)
   del c[" "]
   del c["\n"]
#    c.pop(" ")
#    c.pop("\n")
   print(c)
    
# ### 8. Duplicate so‘zlar
# Fayldagi takroriy so‘zlarni top.

with open("text.txt", "r") as f:
   text = f.read().split()

   c=dict()
   for i in text:
       c[i] = text.count(i)
   d=dict()
   for key,value in c.items():
      if value>1:
         d[key]=value

   print(d)


# ### 9. Eng ko‘p ishlatilgan so‘z

# Faylda eng ko‘p uchragan so‘zni aniqlash.
with open("text.txt", "r") as f:
   text = f.read().split()

   c=dict()
   for i in text:
       c[i] = text.count(i)
       l=max(c.values())
   for j,m in c.items():
      if l==m:
         print(f"eng kop soz: {j} sozi {m} marta")

# ### 10. Faylni filter qilish

# Faqat 5 harfdan uzun so‘zlarni yangi faylga yoz.

with open("text.txt", "r") as f:
   text = f.read().split()

   c=dict()
   for i in text:
       c[i] = text.count(i)
   for j,m in c.items():
      if m>5:
         with open("yangi.txt", "w") as f:
            f.write(j)
         
