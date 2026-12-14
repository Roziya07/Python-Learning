# # #Homework
# # # ### 1.

# # # Foydalanuvchidan 5 ta son olib, listga saqlang va listni chiqaring.
# # a=int(input("a= "))
# # b=int(input("b= "))
# # c=int(input("c= "))
# # d=int(input("d= "))
# # e=int(input("e= "))

# # m=list((a,b,c,d,e))
# # print(m)
# # # ### 2.

# # # Listdagi barcha elementlar yig'indisini toping.
# # # Misol:
# # c=0
# # # [1,2,3,4]Natija:10
# # a=[1,2,3,4]
# # for i in a:
# #     c+=i
# # print(c)

# # ### 3.

# # # Listdagi eng katta elementni toping (`max()` ishlatmasdan).
# # a=[1,2,3,4]
# # mx=a[0]
# # for i in a:
# #     if mx<i:
# #         mx=i
# # print(mx)

# # ### 4.

# # Listdagi eng kichik elementni toping (`min()` ishlatmasdan).

# # a=[1,2,3,4]
# # mn=a[0]
# # for i in a:
# #     if mn>i:
# #         mn=i
# # print(mn)
# # ### 5.

# # # Listdagi juft sonlarni alohida listga joylang.
# # a=[1,2,3,4]
# # b=[]
# # for i in a:
# #     if i%2==0:
# #         b.append(i)
# # print(b)


# # ### 6.

# # # Listdagi toq sonlarni alohida listga joylang.

# # a=[2,7,8,1,6]
# # b=[]
# # for i in a:
# #     if i%2!=0:
# #         b.append(i)
# # print(b)
# # ### 7.

# # # Listni teskari tartibda chiqaring (`reverse()` ishlatmasdan).
# # a=[2,7,8,1,6]
# # print(a[::-1])

    

# # ### 8.

# # # Listdagi elementlar sonini toping (`len()` ishlatmasdan).
# # a=[2,7,8,1,6]
# # s=0
# # for i in a:
# #     s+=1
# # print(s)

# # ### 9.

# # # Tuple ichidagi barcha elementlar yig'indisini toping.

# # # Misol:

# # # (4,5,6)Natija:15
# # a=(4,5,6)
# # c=0
# # for i in a:
# #     c+=i
# # print(c)


# # ### 10.
# # a=(4,5,6)
# # c=[]
# # # Tuple ni listga aylantiring.
# # for i in a:
# #     c.append(i)
# # print(c)

# # # 🟡 MEDIUM (11–20)

# # ### 11.

# # # Listdagi eng katta va eng kichik element orasidagi farqni toping.
# # a=[2,7,8,1,6]
# # print(max(a)-min(a))

# # ### 12.

# # #Listdagi takrorlangan elementlarni olib tashlang.

# ## Misol:

# # # [1,2,2,3,1,4]Natija:
# # # [1,2,3,4]
# # a=[1,2,2,3,1,4]
# # b=[]
# # for i in a:
# #     if i not in b:
# #         b.append(i)
# # print(b)

# # # ### 13.

# # # Listdagi ikkinchi eng katta sonni toping.
# # a=[2,7,8,1,6]
# # a.sort()
# # print(a[-2])

# # ### 14.

# # # Listdagi ikkinchi eng kichik sonni toping.

# # a=[2,7,8,1,6]
# # a.sort()
# # print(a[1])
# # ### 15.

# # # Ikki listni birlashtiring.
# # a=[2,7,8,1,6]
# # b=[5,9]
# # a.extend(b)
# # print(a)

# # ### 16.

# # # Ikki listda umumiy elementlarni toping.

# # # Misol:

# # a=[1,2,3,4]
# # # [3,4,5]Natija:
# # b=[3,4]
# # c=[]
# # for i in a:
# #     if i in b:
# #         c.append(i)
# # print(c)

# # ### 17.

# # # Listdagi barcha musbat sonlarni hisoblang.
# # a=[2,7,-8,1,-6]
# # b=0
# # for i in a:
# #     if i>0:
# #         b+=1
# # print(b)


# # ### 18.

# # # Listdagi manfiy sonlarni alohida listga yig'ing.
# # a=[2,7,-8,1,-6]
# # b=[]
# # for i in a:
# #     if i<0:
# #         b.append(i)
# # print(b)

# # ### 19.

# # # Tuple ichidagi juft sonlarni chiqaring.
# # a=(2,7,8,1,6)
# # for i in a:
# #     if i%2==0:
# #         print(i, end=" ")

# # print()
# # ### 20.

# # Tuple ichidagi eng ko'p uchragan elementni toping.

# # a=(2,7,2,6,8,3,1,3,6,3)
# # b=a[0]
# # for i in a:
# #     if a.count(i)>a.count(b):
# #         b=i
# # print(b)
# # # 🔴 HARD (21–30)

# # ### 21.

# # # Listni o'sish tartibida saralang (`sort()` ishlatmasdan).

# # a=[2,7,8,1,6]
# # for i in range(len(a)):
# #     for j in range(len(a)-i-1):
# #         if a[j]>a[j+1]:
# #             a[j],a[j+1]=a[j+1],a[j]

# # print(a)


        

# # ### 22.

# # Listni kamayish tartibida saralang (`sort()` ishlatmasdan).
# # a=[2,7,8,1,6]
# # for i in range(len(a)):
# #     for j in range(len(a)-i-1):
# #         if a[j]>a[j+1]:
# #             a[j],a[j+1]=a[j+1],a[j]

# # print(a[::-1])

# # ### 23.

# # # Listdagi elementlarning uchrashish sonini hisoblang.

# # # Misol:

# # # [1,2,2,3,1]Natija:1->22->23->1
# # a=[1,2,2,3,1]
# # b=[]
# # for i in a:
# #     if i not in b:
# #         b.append(i)

# # for i in b:
# #     print(i,"->", a.count(i))

# # ### 24.

# # # List palindrome ekanligini tekshiring.

# # # Misol:
# # a=[1,2,3,2,1]
# # # [1,2,3,2,1]Natija:True
# # if a == a[::-1]:
# #     print(True)
# # else:
# #     print(False)


# # ### 25.

# # Listni chapga 1 ta elementga aylantiring (Left Rotation).

# # Misol
# # [1,2,3,4,5]Natija:
# # [2,3,4,5,
# a=[1,2,3,4,5]

# a=a[1:]+[a[0]]

# print(a)

# # ### 26.

# # Listni o'ngga 1 ta elementga aylantiring (Right Rotation).

# # Misol
# # [1,2,3,4,5]Natija:
# # [5,1,2,3,
# a=[1,2,3,4,5]

# a=[a[-1]+[a[:-1]]]

# print(a)

# # ### 27.

# # Ikki list bir xil elementlardan tashkil topganligini tekshiring (tartibi muhim emas).

# # Misol
# # [1,2,3]
# # [3,2,1]Natija:Tr

# a=[1,2,3]
# b=[3,2,1]

# print(sorted(a)==sorted(b))
# # ### 28.

# # Tuple ichidagi barcha elementlarni takrorlanishsiz yangi tuplega o'tkazing.

# # Misol
# # (1,2,2,3,1)Natija:
# # (1,2,
# a=(1,2,2,3,1)
# b=[]

# for i in a:
#     if i not in b:
#         b.append(i)

# print(tuple(b))


# # ### 29.

# List ichida eng uzun ketma-ket o'suvchi qismni toping.
a=[1,2,1,3,1,2,3,4,0]
n=len(a)
cnt=1
mx=0
t=0
for i in range(n-1):
    if a[i]<a[i+1]:
        cnt+=1
    else:
        if mx<cnt:
            t=i-cnt+1
            mx=cnt
        cnt=1
print(a[t:t+mx])
# Misol
# [1,2,3,1,2,3,4,0]Natija:
# [1,2,3,


# ### 30.

# # List ichida nechta turli (unique) element borligini aniqlang (`set()` ishlatmasdan).

# # Misol
# # [1,2,2,3,4,4,5]Natija
# a=[1,2,2,3,4,4,5]
# b=[]
# for i in a:
#     if i not in b:
#         b.append(i)

# print(len(b))

