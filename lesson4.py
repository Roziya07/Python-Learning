#PRACTICE1
# 1. Juft sonlarni chiqar

numbers= [1,2,3,4,5]

# faqat juft sonlarni print qil

for i in numbers:
    if i%2==0:
        print(i, end=" ")

print()

# 2. Katta harflarga o‘tkaz

names= ["ali","vali","hasan"]
for i in range(len(names)):
    names[i]=names[i].upper()

print(names)
# hammasini katta harfga o‘tkaz (upper)

#  3. Musbat sonlarni yangi listga yig‘

numbers= [-1,2,-3,4]
b=[]

# musbatlarni yangi listga append qil
 
for i in numbers:
    if i>0:
        b.append(i)

print(b)

#4
numbers= [1,2,3,4]
if 3 in numbers:
    print("bor")
else:
    print("yo'q")
# agar 3 bo‘lsa "bor" aks holda "yo‘q"

#5

numbers= [5,2,8,1]

# sort ishlatib eng kichikni chiqar
numbers.sort()
print(numbers[0])
#6

numbers= [1,2,3,4,5]

# 2 dan katta sonlarni remove qilib tashla
for i in numbers[:]:
    if i>2:
        numbers.remove(i)
print(numbers)
#7

numbers= [1,2,2,3,3,3]

# har bir son nechta ekanini chiqar
for i in numbers:
    if numbers.index(i)==numbers.index(i):       
      print(i, numbers.count(i))

#8
numbers= [1,2,3,4]

# reverse() ishlatmasdan teskari list yarat
b=[]
for i in numbers:
    b.insert(0,i)
print(b)
#9
numbers= [3,7,2,9,1]

# yangi listga faqat 5 dan kattalarni qo‘sh
b=[]
for i in numbers:
    if i>5:
        b.append(i)
print(b)
#   10

a= [1,2,3]
b= [4,5]
a.extend(b)
print(a)
# extend yordamida birlashtir

#11

numbers= [1,2,2,3,3,3,4]
p=numbers[0]
for i in numbers:
    if numbers.count(i)>numbers.count(p):
        p=i
print(p)
# eng ko‘p takrorlangan sonni top

#12
numbers= [1,2,2,3,4,4]

# faqat unique list hosil qil
b=[]
for i in numbers:
    if i not in b:
        b.append(i)
print(b)
#13

words= ["level","python","madam"]
for i in words:
    if i==i[::-1]:
        print(i)
# palindrome so‘zlarni chiqar

#14

words= ["ali","valijon","hasan"]
eng_uzun=words[0]
for i in words:
    if len(i)>len(eng_uzun):
        eng_uzun=i
print(eng_uzun)
# eng uzun so‘zni chiqar

#15
numbers= [5,3,1,4]
for i in range(len(numbers)):
    for j in range(len(numbers)-i-1):
        if numbers[j]>numbers[j+1]:
            numbers[j],numbers[j+1]=numbers[j+1],numbers[j]


print(numbers)
# sort() ishlatmasdan tartibla (bubble sort kabi)

