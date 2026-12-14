#practice2

# ### 1️⃣ Sonni solishtirish

# Foydalanuvchidan 2 ta son olib, qaysi biri katta ekanini chiqar.

a=int(input("a= "))
b=int(input("b= "))

if a>b:
    print(a)
elif a<b:
    print(b)
else:
    print('teng')


# ### 2️⃣ Juft yoki toq

# Son kiritiladi. U:

# - juftmi
# - toqmi
# aniqla.

a=int(input("a= "))
if a%2==0:
    print("juft")
else:
    print("toq")

# ### 3️⃣ Musbat/manfiy/0

# Sonni tekshir:

# - musbat
# - manfiy
# - 0

a=int(input("a= "))
if a>0:
    print("musbat")
elif a<0:
    print('manfiy')
else:
    print("0")

# ### 4️⃣ Faslni aniqlash

# Oy nomi beriladi (masalan: `"March"`). Qaysi fasl ekanini chiqar.
a=(input("Oy nomi: "))
if a in ["Yanvar", "Fevral", "Dekabr"]:
    print("Qish")
elif a in ["Mart", "Aprel", "May"]:
    print("Bahor")
elif a in ["Iyun", "Iyul", "Avgust"]:
    print("Yoz")
elif a in ["Sentabr", "Oktabr", "Noyabr"]:
    print('Kuz')
else:
    print("yo'q")

# ### 5️⃣ Ro‘yxatni chiqarish

# List berilgan:

# ```
a= [1,2,3,4,5]
# ```
for i in a:
    print(i, end=" ")
# for yordamida barcha elementlarni chiqar.


# # 🟡 MEDIUM (o‘rta daraja) – 5 ta

# ### 6️⃣ Murakkab tekshiruv

# Son berilgan:

# - musbat va juft
# - musbat va toq
# - manfiy va juft
# - manfiy va toq
# aniqlab chiqar.
a=int(input("a= "))

if a>0 and a%2==0:
    print('musbat va juft')
elif a>0 and a%2==1:
    print('musbat va toq')
elif a<0 and a%2==0:
    print("manfiy va juft")
elif a<0 and a%2==1:
    print('manfiy va toq') 
else:
    print("nol")
# ### 7️⃣ Listdan element o‘chirish

# Listda 67 sonlari bor:

# ```
a= [12,67,45,67,89]
# ```
while 67 in a:
    a.remove(67)
# Barcha 67 larni o‘chir.


# ### 8️⃣ Eng katta son

# List berilgan:

# ```
a= [12,45,67,23,89]
# ```
b=a[0]
# Eng katta elementni top.
for i in a:
    if i>b:
        b=i

print(b)

# ### 9️⃣ while bilan hisoblash

# Foydalanuvchi `"exit"` yozmaguncha:

# - input ol
# - ekranga chiqar
a = input("Qiymat kiriting: ")

while a != "exit":
    print(a)
    a = input("Qiymat kiriting: ")

# ### 🔟 Index bilan chiqarish

# List elementlarini index bilan chiqar:

# ```
# Index: 0 -> 10
# Index: 1 -> 20
# ```

a = [10, 20, 30, 40]

for i in range(len(a)):
    print("Index:", i, "->", a[i])
# # 🔴 HARD (qiyin daraja) – 5 ta

# ### 1️⃣1️⃣ Mini kalkulyator

# Foydalanuvchi:

# - 2 ta son
# - amal (`+`, , , `/`)

# kiritadi → natijani chiqar.
a = int(input("a= "))
b = int(input("b= "))
amal = input("Amal: ")

if amal == "+":
    print(a + b)
elif amal == "-":
    print(a - b)
elif amal == "*":
    print(a * b)
elif amal == "/":
    if b != 0:
        print(a / b)
    else:
        print("0 ga bo'lish mumkin emas")
else:
    print("xatolik")

# ### 1️⃣2️⃣ Palindrom tekshiruvchi

# So‘z kiritiladi:

# ```
# madam → True
# hello → False
# ```
a = input("So'z kiriting: ")

if a == a[::-1]:
    print(True)
else:
    print(False)

# ### 1️⃣3️⃣ Listni sort qilish (o‘zing yoz)

# ```
# a= [5,2,9,1]
# ```

# .sort() ishlatmasdan o‘sish tartibida joylashtir.
a = [5, 2, 9, 1]

for i in range(len(a)):
    for j in range(i + 1, len(a)):
        if a[i] > a[j]:
            a[i], a[j] = a[j], a[i]

print(a)

# ### 1️⃣4️⃣ Sonlar yig‘indisi

# Foydalanuvchi son kiritadi (masalan 5):

# ```
# 1 + 2 + 3 + 4 + 5 = 15
# ```

a = int(input("a= "))
s = 0

for i in range(1, a + 1):
    s = s + i

print(s)
# ### 1️⃣5️⃣ Eng ko‘p uchraydigan element

# List:

# ```
a= [1,2,2,3,3,3,4]
# ```
b=a[0]
for i in a:
    if a.count(i)>a.count(b):
        b=i
print(b)


    