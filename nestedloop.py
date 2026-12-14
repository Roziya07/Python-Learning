# #1
# '''n soni berilgan.
# Quyidagi yig'indini hisoblovchi dastur yozing.
# (1 + 1/2 + 1/3 + 1/4 ..... 1/n ).'''
# s=0
# n=int(input("n= "))
# for i in (1,n+1):
#     s+=1/n
# print(s)

# #2
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.'''

# n=int(input("n= "))
# for i in range(n):
#     for j in range(n):
#         print("*", end="")
#     print()

# #3
# '''n soni berilgan.
# Geometrik shakilni ekranga chiqaring. hammasi tipa matritsa korinish'''

# n=int(input("n= "))

# for i in range(n):
#     for j in range(n):
#         print(f"({i},{j})", end=" ")
#     print()

# #4
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.C'''

# n=int(input("n= "))

# for i in range(n):
#     print()
#     for j in range(n):
#         if i==0 or i==n-1 or j==0:
#             print(f"({i},{j})", end=" ")

# #5
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# 0,0) (0,1) (0,2) (0,3) (0,4) (0,5) (0,6) (0,7) (0,8) (0,9)                                                                                   
# (1,0)      (1,2)       (1,4)       (1,6)        (1,8)                                                                                         
# (2,0)      (2,2)       (2,4)       (2,6)        (2,8)                                                                                         
# (3,0)      (3,2)       (3,4)       (3,6)        (3,8)                                                                                         
# (4,0)      (4,2)       (4,4)       (4,6)        (4,8)                                                                                         
# (5,0)      (5,2)       (5,4)       (5,6)        (5,8)                                                                                         
# (6,0)      (6,2)       (6,4)       (6,6)        (6,8)                                                                                         
# (7,0)      (7,2)       (7,4)       (7,6)        (7,8)                                                                                         
# (8,0)      (8,2)        (8,4)      (8,6)        (8,8)                                                                                         
# (9,0) (9,1) (9,2) (9,3) (9,4) (9,5) (9,6) (9,7) (9,8) (9,9)'''

# n=int(input("n= "))
# for i in range(n):
#     print()
#     for j in range(n):
#         if i==0 or i==n-1 or j%2==0:
#             print(f"({i},{j})", end="")

# #6
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# Namuna: n = 10

# 0       1        2      3       4        5      6       7       8        9                                                                       
# 10      11      12      13      14      15      16      17      18      19                                                                      
# 20      21      22      23      24      25      26      27      28      29                                                                      
# 30      31      32      33      34      35      36      37      38      39                                                                      
# 40      41      42      43      44      45      46      47      48      49                                                                      
# 50      51      52      53      54      55      56      57      58      59                                                                      
# 60      61      62      63      64      65      66      67      68      69                                                                      
# 70      71      72      73      74      75      76      77      78      79                                                                      
# 80      81      82      83      84      85      86      87      88      89                                                                      
# 90      91      92      93      94      95      96      97      98      99
# '''
# s=0
# n=int(input("n= "))
# for i in range(n):
#     print()
#     for j in range(n):
#         print(s,end=" ")
#         s+=1

# #7
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# n nechta bo'lsa diaganaliga chiqadigan  yulduzchalar soni ham shuncha bo'lishi kerak.
# Namuna
# Masalan n = 5
# *
#  *
#   *
#    *
#     * '''
# n=int(input("n= "))
# for i in range(n):
#     for j in range(n):
#         if i==j:
#             print('*',end=" ")
#         else:
#            print(' ',end=" ") 
#     print()   

# #8
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# (0,0)
#     (1,1)
#         (2,2)
#             (3,3)
#                 (4,4)
#                     .
#                       .
#                        (n,n) 

# '''
# n=int(input("n= "))
# for i in range(n+1):
#     for j in range(n+1):
#         if i==j:
#             print(f"({i},{j})", end=" ")
#         else:
#             print(' ', end=" ")
#     print()

#9
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# n nechta bo'lsa diaganaliga chiqadigan yulduzchalar soni ham shuncha bo'lishi kerak.
# Namuna
# Masalan: n = 6 
#       *
#      *
#     *
#    *
#   *
#  * '''
# n=int(input("n= "))
# for i in range(n):
#     for j in range(n):
#         if i==(n-j-1):
#             print('*',end=" ")
#         else:
#            print(' ',end=" ") 
#     print()  

# #10
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# n nechta bo'lsa bo'yiga  chiqadigan  yulduzchalar soni ham shuncha bo'lishi kerak. 
# Namuna
# Masalan: n = 5
#  *
#  **
#  ***
#  ****
#  ***** '''
# n=int(input("n= "))
# for i in range(n+1):
#     print('*'*i)  

# #11
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# n nechta bo'lsa bo'yiga  chiqadigan  yulduzchalar soni ham shuncha bo'lishi kerak. 
# Namuna
# Masalan: n = 5

#  *****
#  ****
#  ***
#  **
#  * '''
# n=int(input("n= "))
# for i in range(n):
#     for j in range(n):
#         if n-i>j:
#             print('*',end=" ")
#         else:
#            print(' ',end=" ") 
#     print() 

# #12
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# Namuna
# Masalan: n = 5

#  1
#  12
#  123
#  1234
#  12345 '''
# n=int(input("n= "))
# for i in range(n):
#     for j in range(n):
#         if i>=j:
#             print(j+1, end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# #13
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# Namuna
# Masalan: n = 5

#  1
#  22
#  333
#  4444
#  55555'''
# n=int(input("n= "))

# for i in range(1, n+1):
#     print(f"{i}"*i)

# #14
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# Namuna
# Masalan: n = 5
# *****
#   *****
#    *****
#     *****
#      *****'''

# n=int(input("n= "))

# for i in range(n):
#     print(" "*i + "*"*n)

# #Misol15
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# Namuna
# Masalan: n = 5
#   *****
#   *     *
#   *     *
#   *     *
#   *****'''

# n=int(input("n= "))
# for i in range(n):
#     for j in range(n):
#         if i==0 or i==n-1 or j==0 or j==n-1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

# #16
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# Namuna
# Masalan: n = 5
#  *++++
#  -*+++
#  --*++
#  ---*+
#  ----*      '''

# n=int(input("n= "))
# for i in range(n):
#     for j in range(n):
#         if i==j:
#             print("*", end=" ")
#         elif i>j:
#             print("-", end=" ")
#         else:
#             print("+", end=" ")
#     print()

# #17
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# Namuna
# Masalan: n = 5

#  *   *
#   * *
#    *
#   * *
#  *   *'''
# n=int(input("n= "))
# for i in range(n):
#     for j in range(n):
#         if i==j or i==n-1-j:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

# #18
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# Namuna
# Masalan: n = 5
#      *****
#     *****
#    *****
#   *****
#  ***** '''

# n=int(input("n= "))
# for i in range(n):
#     print(" "*(n-i-1) + "*"*n)

# #19
# '''n soni berilgan.
# Geometrik shakilni ekranga chiqaring.
# Namuna
# Masalan: n = 5

#       *****
#     *      *
#    *      *
#   *      *
#  *****
# '''
# n=int(input("n= "))
# for i in range(n):

#     for j in range(2*n-1):
#         if i+j == n-1 or i+j ==2*(n - 1) or i== 0 and j>= n - 1 or ( i ==n-1 and j <= n - 1):
#             print("*", end="")
#         else:
#             print(" ", end="")
#     print()

# #20
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# Namuna
# Masalan: n = 5

#        *
#       * *
#      * * *
#     * * * *
#    * * * * *'''

# n=int(input("n= "))
# for i in range(n):
#     for j in range(n):
#         if n-i-1>j:
#             print(' ',end="")
#         else:
#            print('* ',end="") 
#     print() 

# #21
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# Namuna
# Masalan: n = 5

# * * * * *
#  * * * *
#   * * *
#    * *
#     *
#      '''

# n=int(input("n= "))
# for i in range(n):
#     for j in range(n):
#         if i>j:
#             print(' ',end="")
#         else:
#            print('* ',end="") 
#     print()

# # 22
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# Namuna
# Masalan: n = 5

#  *****
#   *    *
#     *  *
#       **
#         *'''

# n=int(input("n= "))
# for i in range(n):
#     for j in range(n):
#         if i==j or i==0 or j==n-1:
#             print('*',end=" ")
#         else:
#            print(' ',end=" ") 
#     print()

# # 23
# '''n soni berilgan.

# Geometrik shaklni ekranga chiqaring.

# Namuna

# Masalan: n = 5

#         *
#       ***
#      *****
#     *******
#   *********'''
# n=int(input("n= "))
# for i in range(n):
# #     for k in range(n-i-1):
# #         print(' ', end="")
# #     for j in range(2*i+1):
# #         print("*", end="")
# #     print()

#     print(' '*(n-i-1) +"*"*(2*i+1))


# # 24
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# Namuna
# Masalan: n = 5

#    *********
#     *******
#      *****
#       ***
#         *'''
# n=int(input("n= "))
# for i in range(n):
#     print(" "*(i) +"*"*(2*(n-i)-1))


# # 27
# '''Misol Sharti
# n soni berilgan.
# Geometrik shaklni ekranga chiqaring.
# n bu yerda eng uzun yulduzlar (qator) soni (row number)
# Namuna
# Masalan: n = 5
 
#  *
#  **
#  ***
#  ****
#  *****
#  ****
#  ***
#  **
#  *'''

# n=int(input("n= "))
# for i in range(1,n+1):
#     print("*"*(i))

# for i in range(n):
#     print("*"*(n-i-1))

# # 28
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring
# n bu yerda eng uzun yulduzlar soni (row number)
# Namuna
# Masalan: n = 5
 
#      *
#     * *
#    * * *
#   * * * *
#  * * * * *
#   * * * *
#    * * *
#     * *
#      *
# '''

# n=int(input("n= "))
# for i in range(n):
#     for j in range(n):
#         if n-i-1>j:
#             print(' ',end="")
#         else:
#            print('* ',end="") 
#     print() 
# for i in range(n):
#     for j in range(n):
#         if i>=j:
#             print(' ',end="")
#         else:
#            print('* ',end="") 
#     print()

# # 29
# '''n soni berilgan.
# Geometrik shaklni ekranga chiqaring
# n bu yerda eng uzun yulduzlar soni (row number)
# Namuna
# Masalan: n = 5
 
#       *
#     ***
#    *****
#   *******
# *********
#   *******
#    *****
#     ***
#       *
# '''
# n=int(input("n= "))
# for i in range(1,n):
#         print(' '*(n-i) +"*"*(2*i-1))
# for i in range(n):
#     print(" "*(i) +"*"*(2*(n-i)-1))

