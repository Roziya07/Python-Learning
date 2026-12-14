# #misol1

# # a soni berilgan.  0 dan a gacha bo'lgan sonlaryig'indisini toping  va yig'indini konsolga chiqaring. a sonini ham hisobga oling.
# sum=0
# a=int(input())

# for i in range(a+1):
#     sum+=i

# print(sum)

# #misol2
# # a soni berilgan. 0 dan a gacha bo'lgan juft  sonlar yig'indisini toping  va yig'indini konsolga chiqaring.
# sum=0
# a=int(input())

# for i in range(a+1):
#     if i%2==0:
#         sum+=i

# print(sum)

# #Misol3
# # a soni berilgan. 0 dan  a gacha bo'lgan toq sonlar yig'indisini toping  va yig'indini konsolga chiqaring. a sonini ham inobatga oling
# sum=0
# a=int(input())
# for i in range(a+1):
#     if i%2==1:
#         sum+=i

# print(sum)

# #MIsol4
# #a soni berilgan. 0 dan a gacha bo'lgan 5 ga bo'linadigan sonlar yig'indisini toping va yig'indini konsolga chiqaring. a sonini ham inobatga oling.
# sum=0
# a=int(input())
# for i in range(a+1):
#     if i%5==0:
#         sum+=i
# print(sum)

# #Misol5
# # a soni berilgan. 0 dan a gacha bo'lgan juft sonlar soni toping va konsolga chiqaring. a sonini inobatga olmaymiz.
# sum=0
# a=int(input())
# for i in range(a):
#     if i%2==0:
#         sum+=1
# print(sum)

# #Misol6
# # a, b sonlar berilgan.
# # a va b sonlar orasidagi (butun) sonlar   yig'indisini toping (a sonini inobatga oling) va yig'indini konsolga chiqaring.
# a=int(input())
# b=int(input())
# sum=0
# for i in range(a,b+1):
#     sum+=i
# print(sum)

# #Misol7
# # a va b sonlar orasidagi juft sonlarni sonini toping   (a sonini inobatga oling) va natijani konsolga chiqaring.
# a=int(input())
# b=int(input())
# sum=0
# for i in range(a,b+1):
#     if i%2==0:
#         sum+=1
# print(sum)

# #Misol8
# #a va b sonlar orasidagi 3 ga bo'linadigan sonlarni yig'indisi va sonini konsolga chiqaring. 
# a=int(input())
# b=int(input())
# sum=0
# count=0
# for i in range(a,b+1):
#     if i%3==0:
#         sum+=i
#         count+=1
# print(sum,count)

# #Misol9
# # a va b sonlar orasidagi 2 va 3 ga bo'linadigan sonlarning sonini  konsolga chiqaring. 
# a=int(input())
# b=int(input())
# count=0
# for i in range(a,b+1):
#     if i%3==0 and i%2==0:
#         count+=1
# print(count)

# # Misol10

# #  a va b sonlari orasidagi musbat sonlar sonini toping  va shuni konsolga chiqaring.  b sonini ham inobatga oling.
# a=int(input())
# b=int(input())
# count=0
# for i in range(a,b+1):
#     if i>0:
#         count+=1
# print(count)

# #Misol11
# # a sonini 5 chi darajasini hisoblab konsolga chiqaring
# a=int(input())
# p=1
# for i in range(5):
#     p*=a
# print(p)

# #Misol12
# # a sonini n chi darajasini hisoblaydigan dastur yozing  va hosil bo'lgan sonni konsolga chiqaring.
# a=int(input())
# n=int(input())
# p=1
# for i in range(n):
#     p*=a
# print(p)

# # Misol13
# # a , n sonlari berilgan (a soni 1-9 o'rtasida ).
# # Ketma ketlikni hisoblang. a + aa + aaa + ........  nta a bo'ladi.
# # Yig'indini konsolga chiqarish kerak. 
# a=int(input("a(1-9 orasi)="))
# n=int(input())
# sum=0
# t=0
# for i in range(n):
#     sum=(sum*10+a)
#     t=t+sum

# print(t)

# #Misol14
# '''a soni berilgan.
#  Shu son mukammal raqam yoki yo'qmi shuni aniqlang.
#  Agar mukammal raqam bo'lsa true bo'lmasa false konsolga chiqaring.
# Mukammal raqam deb bo'linuvchilar  yig'indisiga teng bo'ladigan songa (o'zidan tashqari) aytiladi.
# Deylik
#  a = 6, uning bo'linuvchilari 1,2,3
#  6 = 1 + 2 + 3   demak 6 raqami murakkab raqam hisoblanadi.
#  a = 15, uning bo'linuvchilari 1,3,5,
#  1 + 3 + 5 = 8    bo'linuvchilari yig'indisi 8ga teng 15 ga emas. Shuning uchun bu mukammal son emas.'''

# a=int(input("a= "))
# s=0
# for i in range(1,a):
#     if a%i==0:
#         s+=i

# if s==a:
#     print("true")

# else:
#     print("false")

# #Misol15
# '''n  soni berilgan.
# Ketma ketlikni  berilgan   1 + 4 + 9 + 16 +  ... + n*n . Shu ketma ketlikning yig'indisini  hisoblang  va  natijani konsolga chiqaring.
# Masalan n = 6
# Bunda  1 dan 6 gacha bo'lgan sonlarning kvadrati yig'indisini xisoblash kerak.  
# Ya'ni  1 + 4 + 9 + 16 + 25  + 36 = 91 
# To'liq  aytadigan bo'lsam:  1*1 + 2*2 + 3*3 +  4*4 + 5*5 + 6*6     buni  boshqacha qilib yozadigan bo'lsak 1 + 4 + 9 + 16 + 25 + 36   va bularning yig'indisi  91  bo'ladi va 91 ni konsolga chiqarish kerak'''
# n=int(input("n= "))
# s=0

# for i in range(1,n+1):
#     s+=i*i

# print(s)

##Misol16
# '''n soni berilgan (n  uch xonali son deb hisoblang).
# Shu son Armstrong raqami hisoblanadimi yoki yo'qmi ?
# Agar Armsrong raqami bo'lsa  konsolga  true bo'lmasa false chiqaring.
# Armstrong raqam.  n = 153  agar (1*1*1) + (5*5*5) + (3*3*3) = 153. 
# Bu Armstrong raqami deyiladi  bunda sonning raqamlarining kub (153  , 3 xonali bo'lgani uchun )  darajasi yig'indisi o'sha sonning o'ziga teng.
# Masalan: n = 1634  (1*1*1*1) + (6*6*6*6)+ (3*3*3*3)+(4*4*4*4) = 1634
# bunda raqamlarinig 4 chi darajani hisoblaymiz chunki 1634 to'r  xonali son.  Bu son ham Armstrong raqam deyiladi. '''
# n=input("n= ")

# summa = 0

# if n.isdigit():
#     for i in n:
#         summa+=int(i)**len(n)

#     print(summa == int(n))
# else:
#     print(False)
        



# #17
# '''n soni berilgan.
# Shu son tub (prime) ekanligini aniqlang. Agar tub bo'lsa true  bo'lmasa false konsolga chiqaring.
# Tubson  1 ga va o'ziga bo'linadigan sonlar.  Masalan 7. U 1 ga va o'ziga bo'linadi u boshqa songa bo'linmaydi. Uning bo'linuvchilari 2ta''' 
# n=int(input("n= "))
# s=0
# for i in range(1,int(n**0.5+1)):
#     if n%i==0:
#         s+=1
# if s>2:
#     print("false")
# else:
#     print("true") 

# #Misol18
# '''n soni berilgan.
# Shu sonni raqamlarini sonini  konsolga chiqaring'''
# n=int(input("n= "))
# s=0
# while n!=0:
#     n//=10
#     s+=1
# if n==0:
#   print(1)
# print(s)

# #Misol19
# '''n  soni berilgan.
# Shu sonni raqamlarini yig'indisini toping.'''
# n=int(input("n= "))
# s=0
# while n!=0:
#     s=s+n%10
#     n//=10
# print(s)

# #Misol20
# '''n soni berilgan. Shu sonni teskarisini toping va konsolga chiqaring.
# Masalan: n = 12345
# uning teskarisi 54321; '''
 
# n=int(input("n= "))
# s=0
# while n!=0:
#     s=s*10+n%10
#     n//=10
# print(s)

# #Misol20
# '''n soni berilgan. Berilgan son palindrome  ekanligini aniqlang. Agar bo'lsa true bo'lmasa false chiqaring.
# Masalan: n = 12321  bunda chap tomondan va o'ng  tomondan o'qisa ham bir hil bo'lishi kerak.
# Bu misolni while orqali ishlash yaxshiroq edi lekin for ni o'rganish uchun for da ishlaymiz . '''
# n=int(input("n= "))
# t=n
# s=0
# while t!=0:
#     s=s*10+t%10
#     t//=10
# print(s==n)

# #Misol21
# '''n soni berilgan. Berilgan sonning factarialini hisoblang.
# Masalan: 5 ning factoriali   1*2*3*4*5 = 120;   
# Yani 1 dan o'sha songacha bo'lgan sonlarning ko'paytmasi uning
#  faktarialiga teng bo'ladi.  10 ning factariali  teng bo'ladi 1*2*3*4*5*6*7*8*9*10 = 3628800'''
# n=int(input("n= "))
# p=1
# for i in range(1,n+1):
#     p*=i

# print(p)

# #Misol22
# '''n soni berilgan. Berilgan birinchi n ta
# fibanatchi ketma ketligining yig'indisini toping.'''
# n=int(input("n= "))

# # 0 1 1 2 3 5 8 13 21 34
# a = 0    # 0   a = b
# b = 1    # 1
# summa = a+b
# for i in range(n-2):
#     c = a     # 0 # 1 ....n-2     
#     a = b     # 1 # 2 ....n-1
#     b = c + b # 2 # 3 ....n
#     summa+=b

# print(summa)



    






