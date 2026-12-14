#if
# Misol1
'''Berilgan son 10 dan katta bo'lsa unga 3 ni qo'shib konsolga chiqaring.
Agar 10 dan kichik bo'lsa 2ga ko'paytirib natijani konsolga chiqaring.
Agar 10 ga teng bo'lsa 22 sonini konsolga chiqaring.'''

x=int(input('Sonni kiriting: '))

if x>10:
    x+=3
    print(x)

elif x<10:
    x*=2
    print(x)
else:
    print(22)

# Misol2
'''Berilgan a sonini 3ga bo'lgandagi butun 
 qismini b o'zgaruvchiga joylang va b sonini konsolga chiqaring.'''

a=int(input("Sonni kiriting: "))
b=a//3
print(b)

# MIsol3
'''a soni berilgan. a sonini 3ga bo'lgandagi qoldig'ini kansolga chiqaring.'''

a=int(input("Sonni kiriting: "))
print(a%3)

# Misol4

'''Sonning  juft  yoki  toqligini  aniqlang. 
 Agar  juft bo'lsa 'juft' so'zini return qiling. Agar toq bo'lsa 'toq' so'zini return qiling.'''

a=int(input("Sonni kiriting: "))

if a%2==0:
    print('juft')
else:
    print("toq")

# Misol5

'''a va b sonlari berilgan.  Berilgan ikkita sondan kattasini
 konsolga chiqaring. Agar ular teng bo'lsa 'Voy ular teng' yozuvi chiqsin.'''

a=int(input("a= "))
b=int(input("b= "))

if a>b:
    print(a)
elif a<b:
    print(b)
else:
    print('Voy ular teng')

# Misol6
'''a, b, c  sonlari berilgan.  Shu sonlardan eng kattasini toping.'''

a=int(input("a= "))
b=int(input("b= "))
c=int(input("c= "))

if a>=b and a>=c:
    print(a)
elif b>=a and b>=c:
    print(b)
else:
    print(c)

# Misol7

'''a soni berilgan. Sonning musbat yoki manfiy
ekanligini aniqlang. Son 0 ga teng bo'lsa, 0 ni konsolga chiqaring.'''

a=int(input())

if a>0:
    print("musbat")
elif a<0:
    print("manfiy")
else:
    print("0")

#Misol8
a=int(input())

if a%5==0:
    print("true")
else:
    print("false")

#Misol9
'''Berilgan son 3 va 4 ga bo'linadimi? Agar bo'linsa
 konsolga 'true'  bo'lmasa falseni chiqaring.'''

a=int(input())
if a%3==0 and a%4==0:
    print("true")
else:
    print('false')

#Misol10

'''Berilgan yill kabisa yili ekanligini aniqlang.
 Agar kabisa yili bo'lsa true  konsolga chiqsin.  
 Agar bo'linmasa false  konsolga chiqsin.
Kabisa yil deb 4 yilda birmarta keladigan yilga aytiladi. 
Shu yili kunlar soni 365 emas 366 ga teng bo'ladi. Bu yili fevral oyida 29 kun bo'ladi.'''

a=int(input())

if  a%4==0 and a%100!=0 or a%400==0:
    print('true')
else:
    print('false')


#Misol11
'''c char berilgan. Berilgan  char alfavit  yoki raqam
ekanligini aniqlang. Agar alfavit bo'lsa 'alpha' ni'
'  konsolga chiqaring,  agar son bo'lsa 'son' ni  konsolga chiqaring.'''

c =input()

if  c>='0' and c<='9':
    print('son')
else:
    print('alpha')


#Misol12
'''c char berilgan. Berilgan  char katta alfavit yoki kichik alfavit ekanlini aniqlang .
Agar alfavit kichik bo'lsa 'lowerCase' so'zini konsolga chiqaring,  
Agar alfavit katta bo'lsa 'upperCase' ni chiqaring,  agar alfavit  bo'lmasa  'none' ni  chiqaring.'''

c =input()

if  c >='a' and c <='z' :
    print('lowerCase')
elif c >='A' and c <='Z':
    print('upperCase')
else:
    print('none')

#Misol13

'''Berilgan son hafta kunining qaysi kuniga to'g'ri keladi .
Agar kelgan son 1 ga teng bo'lsa 'Dushanba' ni konsolga chiqaring, 
Agar kegan son ikkiga teng bo'lsa  'Seshanba' ni konsolga chiqaring va hz .., 
Agar hafta kuniga to'g'ri kelmasa 'none' konsolga chiqsin.'''

a =int(input())

if a==1: 
    print("Dushanba");
elif a==2: 
    print("Seshanba");
elif a==3: 
    print("Chorshanba");
elif a==4: 
    print("Payshanba");
elif a==5: 
    print("Juma");
elif a==6: 
    print("Shanba");
elif a==7: 
    print("Yakshanba");
else:
    print("none");

#Misol14

'''a,b,c sonlari berilgan . Shu sonlar uchburchakning 
ichki burchaklari ekanligini aniqlang.
Agar berilgan  sonlar uchburchakning burchaklari bo'lsa
 ,  true konsolga chiqaring bo'lmasa false konsolga chiqaring.'''

a=int(input("a= "))
b=int(input("b= "))
c=int(input("c= "))

s= a+b+c

if a>0 and b>0 and c>0 and s==180:
    print("true")
else:
    print("false")

#Misol15

'''a,b,c sonlari berilgan . Shu sonlar 
uchburchakning tomonlari ekanligini aniqlang.
Agar kelgan sonlar uchburchakning tomonlari bo'lsa ,
true  konsolga  chiqaring,  bo'lmasa false konsolga chiqaring.'''

'''Demak  a,b,c sonlari uchburchakning tomoni bo'lishi uchun ular dan 
 xohlagan 2tasini yig'indisi 3chisidan katta bo'lishi kerak. 
Boshqacha aytadigan bo'lsak 1ta  tomoni qolgan 2ta tomoni
 yi'gindisidan kichik bo'lishi kerak.'''

a=int(input("a= "))
b=int(input("b= "))
c=int(input("c= "))

if a< b+c and c<a+b and b<a+c:
    print("true")
else:
    print("false")

#Misol16
''' a,b,c sonlari berilgan. Bu sonlar uchburchakning 3ta tomonidir. 
 Uchburchak ning shakli qanday ekanligini aniqlang.
Agar teng tomonli bo'lsa  'equilateral' so'zini konsolga chiqaring.
Agar teng yonli bo'lsa  'isosceles' so'zini konsolga chiqaring.
Agar ixtiyoriy  bo'lsa  'scalene'  so'zini konsolga chiqaring.'''

a=int(input("a= "))
b=int(input("b= "))
c=int(input("c= "))

if  a==b and b==c:
    print("equilateral")
elif a==b or b==c or c==a:
    print("isosceles")
else:
     print("scalene")

#Misol17
'''Berilgan 3 ta sondan nechtasi musbat ekanligini 
aniqlovchi dastur yozing va musbat sonlar sonini konsolga chiqaring.'''

a=int(input("a= "))
b=int(input("b= "))
c=int(input("c= "))
n = 0
      
if  a>0:
    n+=1

if  b>0:
    n+=1

if  c>0:
    n+=1
    
print(n)

#MIsol18

'''a, b sonlari berilgan.
Berilgan ikkita sondan  kichigini  toping  va shu sonni 
konsolga chiqaring. Agar ular teng bo'lsa 
'teng' so'zini konsolga chiqaring.'''

a=int(input("a= "))
b=int(input("b= "))

if a>b:
    print(b)
elif a<b:
    print(a)
else:
    print('teng')

#Misol19

'''a, b, c sonlari berilgan. Berilgan uchta 
sonning o'rtacha qiymatini  hisoblovchi dastur 
yozing  va shu sonni konsolga chiqaring. '''

a=int(input("a= "))
b=int(input("b= "))
c=int(input("c= "))
 
n=a+b+c  
ortacha=n/3
     
print(ortacha) 

#Misol20

'''a, b, c sonlar berilgan.

Agar sonlar o'sish tartibida  joylashgan bo'lsa  1 ni konsolga chiqaring.
Agar kamayish tartibda bo'lsa 2 konsolga chiqaring.
Agar eng kattasi b bo'sa  b ni konsolga chiqaring.
Agar ular teng bo'lsa 5 ni konsolga chiqaring.
Bo'lmasa 0 ni konsolga chiqaring'''

a=int(input("a= "))
b=int(input("b= "))
c=int(input("c= "))

if a<b and b<c:
    print(1)

elif a>b and b>c:
    print(2)

elif a<b and c<b:
    print(b)

elif a==b and b==c:
    print(5)
else:
    print(0)

#MIsol21
'''a, b, c sonlar berilgan.

Agar shu solarning ikkitasi o'zaro teng bo'lsa  teng bo'lmagan sonni konsolga chiqaring, aks holda 0 ni chiqaring. '''

a=int(input("a= "))
b=int(input("b= "))
c=int(input("c= "))

if a==b:
    print(c)
elif b==c:
    print(a)
elif c==a:
    print(b)
else:
    print(0)

# M22
# Sonlar o'qida a,b sonlari berilgan. Ular orasidagi masofani toping.
a=int(input("a= "))
b=int(input("b= "))
if a>b:
    print(a-b)
elif a<b:
    print(b-a)
else:
    print("0")




# m23
# Sonlar o'qida a nuqta berilgan.
# Shu nuqtadan 0 gacha bo'lgan masofani toping.

a=int(input("a= "))
if a>0:
    print(a)
elif a<0:
    print((-1)*a)
else:
    print("0")

# m24

# a soni berilgan. 1 - 999 sonlar orasida.


# Agar a soni 1 honali son bo'lsa 1 ni return qiling.
# Agat a soni 2 honali son bo'lsa 2 ni return qiling.
# Agar a soni 3 honali bo'lsa 3 ni return qiling.
a=int(input("a(1-999 orasi)= "))
if a>0 and a<10:
    print(1)
elif a>9 and a<100:
    print(2)
elif a>99 and a<1000:
    print(3)
else:
    print("1-999 orasida emas")

# m25
# a, b, c, d sonlar berilgan.

# Agar ularning qiymati barchasi musbat   bo'lsa true konsolga chiqaring bo'lmasa false ni konsolga chiqaring. 
a=int(input("a= "))
b=int(input("b= "))
c=int(input("c= "))
d=int(input("d= "))
if a >0 and b > 0 and c > 0 and d >0: 
    print("true")
else: 
    print("false")


# m26
# a, b, c sonlar berilgan (0 emas).

# Agar  3 ta son ham toq bo'lsa 1 ni konsolga chiqaring. 
# Agar 3 ta son ham juft bo'lsa 2 ni konsolga chiqaring. 
# Agar xohlagan bittasi toq bo'lsa 3 ni konsolga chiqaring.
# Agar shartlarni qanoatlantirmasa  0 ni konsolga chiqaring.
a=int(input("a= "))
b=int(input("b= "))
c=int(input("c= "))
if a%2==1 and b%2==1 and c%2==1: 
    print("1")
elif a%2==0 and b%2==0 and c%2==0: 
    print("2")
elif a%2==1 or b%2==1 or c%2==1: 
    print("3")
else:
    print("0")

# m27
# a, b, c sonlar berilgan (0 emas).

# Agar xohlagan 2 tasi juft bo'lsa 1 ni konsolga chiqaring.
# Agar xohlagan 2 tasi toq bo'lsa 2 ni konsolga chiqaring
# bo'lmasa 0 ni konsolga chiqaring.
a=int(input("a= "))
b=int(input("b= "))
c=int(input("c= "))

if (a%2==0 and b%2==0) or (a%2==0 and c%2==0) or (b%2==0 and c%2==0):
    print(1)
elif (a%2==1 and b%2==1) or (a%2==1 and c%2==1) or (b%2==1 and c%2==1):
    print(2)
else:
    print(0)
# m28
# Raqamlar yig'indisi(xatolik bor ekan )


# m29
# a, b, c sonlari berilgan.
a=int(input("a= "))
b=int(input("b= "))
c=int(input("c= "))

# Shu sonlardan uch xonali son yasang. Agar xohlagan son 0 ga teng yoki  kichik bo'lsa 0 ni konsolga chiqaring.

if 0 <=a<= 9 and 0 <= b <= 9 and 0 <= c <= 9:
    print(a*100 + b*10 + c)
else:
    print(0)

