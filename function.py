# # Practise
# os, math, datetime..
# ## 🟢 EASY — 1–15
# ### Functions / Arguments / Return

# **1.** `greet(name)` funksiyasini yozing. U:

# Hello, Ali!
# ko‘rinishida salomlashsin.

def greet(name):
    return f"Hello, {name}!"

print(greet("Ali"))



# **2.** `square(n)` funksiyasini yozing. Berilgan sonning kvadratini `return` qilsin.
def square(n):
    return n**2
print(square(5))


# **3.** `is_even(n)` funksiyasini yozing. Son juft bo‘lsa `True`, aks holda `False` qaytarsin.
def is_even(n):
    if n%2==0:
        return True
    else:
        return False
print(is_even(5))


# **4.** `max_of_two(a, b)` funksiyasini yozing. Ikki sonning kattasini `return` qilsin.
def max_of_two(a, b):
    if a>b:
        return a
    else:
        return b
print(max_of_two(5,7))

# **5.** `calculate_age(birth_year, current_year)` funksiyasini yozing.

# Masalan:

# calculate_age(2005, 2026)
# → 21

def calculate_age(birth_year, current_year):
    return (current_year-birth_year)

print(calculate_age(2007,2026))

# ### Default arguments

# **6.** `power(number, exponent=2)` funksiyasini yozing.

# power(5)
# → 25

# power(2, 3)
# → 8
def power(number, exponent=2):
    return (number**exponent)
print(power(5))
    


# **7.** `greet(name, message="Hello")` funksiyasini yozing.

# greet("Ali")
# → Hello Ali

# greet("Ali", "Welcome")
# → Welcome Ali
def greet(name, message="Hello"):
    return f"{message} {name}"
print(greet("Roziya"))

# ### Return

# **8.** `calculate(a, b)` funksiyasi `a+b`, `a-b`, `a*b` natijalarini bir vaqtning o‘zida qaytarsin.

def calculate(a, b):
    return a+b, a-b, a*b

print(calculate(55,72))

# Natija tuple bo‘lsin.

# **9.** `min_max(numbers)` funksiyasini yozing. List ichidan minimum va maksimumni qaytarsin.

# min_max([4, 8, 1, 9, 3])
# → (1, 9)

def min_max(numbers):
    return min(numbers), max(numbers)

print(min_max([4, 8, 1, 9, 3]))   
# ### `args`

# **10.** `sum_all(*args)` funksiyasini yozing.

# sum_all(1, 2, 3)
# → 6

# sum_all(10, 20, 30, 40)
# → 100
def sum_all(*args):
    return sum(args)

print(sum_all(1, 2, 3))
print(sum_all(10, 20, 30, 40))
# **11.** `multiply_all(*args)` funksiyasini yozing.

# multiply_all(2, 3, 4)
# → 24
def multiply_all(*args):
    s=1
    for i in args:
        s*=i
    return s

print(multiply_all(2, 3, 4))

# **12.** `find_max(*args)` funksiyasini yozing. Istalgan miqdordagi sonlardan eng kattasini toping.
def find_max(*args):
    return max(args)

print(find_max(2, 30, 4))

# ### `*kwargs`

# **13.** `show_info(**kwargs)` funksiyasini yozing.

# show_info(
#     name="Ali",
#     age=21,
#     city="Tashkent"
# )

# Natijani:

# name: Ali
# age: 21
# city: Tashkent

# ko‘rinishida chiqaring.
def show_info(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}: {value}")


show_info(name="Ali",age=21, city="Tashkent")

# **14.** `create_user(**kwargs)` funksiyasini yozing. `name`, `age`, `email` kabi ma'lumotlarni dictionary qilib qaytarsin.
def create_user(**kwargs):
    return kwargs
print(create_user(name="Ali",age=21, email="a@g.uz"))

# **15.** `count_kwargs(**kwargs)` funksiyasini yozing. Nechta keyword argument berilganini qaytarsin.

def count_kwargs(**kwargs):
    return len(kwargs)
print(count_kwargs(a=7,name="Roziya"))
# # 🟡 MEDIUM — 16–35

# ## Argument passing

# **16.** Quyidagi funksiyani to‘g‘ri chaqiring:

# def introduce(name, age, city):
#     ...

# Funksiyani **positional argument** bilan ham, **keyword argument** bilan ham chaqirib ko‘ring.
def introduce(name, age, city):
    return f"Name: {name}, Age: {age}, City: {city}"

print(introduce("Roziya", 19, "Tashkent"))
print(introduce(name="Roziya", age=19, city="Tashkent"))


# **17.** Quyidagi funksiyani yozing:

# def calculate_price(price, quantity, discount=0):
#     ...

# Agar discount berilsa, chegirmadan keyingi umumiy narxni qaytarsin.
def calculate_price(price, quantity, discount=0):
    return price*quantity*(1-discount/100)

# **18.** Quyidagi funksiyani yozing:

# def calculate_total(*prices, discount=0):
#     ...

# Masalan:

# calculate_total(100, 200, 300, discount=10)

# barcha narxlarni qo‘shib, 10% discount bersin.
def calculate_total(*prices, discount=10):
    return sum(prices)*(1-discount/100)

print(calculate_total(2,3,4))
        


# ## `args` + `*kwargs`

# **19.** `profile(name, *skills, **info)` funksiyasini yozing.

# Masalan:

# profile(
#     "Ali",
#     "Python",
#     "Django",
#     "FastAPI",
#     age=21,
#     city="Tashkent"
# )

# Natijani chiroyli chiqarish kerak.
def profile(name, *skills, **info):
    print(name)
    for i in skills:
        print(i)
    for key, value in info.items():
        print(f"{key}: {value}")

profile(
    "Ali",
    "Python",
    "Django",
    "FastAPI",
    age=21,
    city="Tashkent"
)


# **20.** `debug(*args, **kwargs)` funksiyasini yozing. Unga nima berilsa hammasini chiqarib bersin.
def debug(*args, **kwargs):
    for i in args:
        print(i)
    for key, value in kwargs.items():
        print(f"{key}: {value}")



# **21.** `merge_data(*dicts)` funksiyasini yozing.

# merge_data(
#     {"name": "Ali"},
#     {"age": 21},
#     {"city": "Tashkent"}
# )

# Natija:

def merge_data(*dicts):
    natija ={}

    for d in dicts:
        natija.update(d)

    return natija


print(merge_data(
    {"name": "Ali"},
    {"age": 21},
    {"city": "Tashkent"}
))

# {
#     "name": "Ali",
#     "age": 21,
#     "city": "Tashkent"
# }


# ## Keyword-only arguments

# **22.** Quyidagi funksiyani yozing:

# def create_user(name, *, age, city):
#     ...

# `age` va `city` faqat keyword orqali berilishi kerak.
def create_user(name, *, age, city):
    pass

print(create_user("Ali",age=2,city="tashkent"))


# **23.** `connect(host, port, *, timeout=30, ssl=True)` funksiyasini yozing.

# Quyidagi chaqiruvlarning qaysi biri ishlashini aniqlang:
def connect(host, port, *, timeout=30, ssl=True):
    pass
connect("localhost", 5432)
# connect("localhost", 5432, 60)
connect("localhost", 5432, timeout=60)


# ## Positional-only arguments

# **24.** Quyidagi funksiyani yozing:

# def divide(a, b, /):
#     ...

# `a` va `b` faqat positional argument bo‘lishini ta'minlang.
def divide(a, b, /):
    pass
divide(2,8)

# **25.** Quyidagi funksiyani yarating:

# def calculate(a, b, /, *, operation):
#     ...

# Masalan:

# calculate(10, 5, operation="add")
def calculate(a, b, /, *, operation):
    if operation=="add":
        return a+b
    elif operation=="subtract":
        return a-b
    elif operation=="multiply":
        return a*b
    elif operation=="divide":
        return a/b
    else:
        return "xatolik"


print(calculate(10, 5, operation="divide"))

# ## Positional-only + Keyword-only

# **26.** Quyidagi funksiyani yozing:

# def create_product(name, price, /, *, category, discount=0):
#     ...

# Product haqida dictionary qaytarsin.
def create_product(name, price, /, *, category, discount=0):
    return {"name": name, "price": price, "category": category, "discount": discount}

print(create_product("Roziya",12,category="olma",discount=5))


# **27.** `request(method, url, /, *, timeout=30, headers=None)` funksiyasini yozing.

# Bu Python'dagi HTTP request funksiyalarining qanday ishlashiga o‘xshash bo‘lsin.

def request(method, url, /, *, timeout=30, headers=None):
    return {"method": method, "url": url, "timeout": timeout, "headers": headers}
    
print(request("POST","https://lms.tuit.uz/student/calendar/30221",timeout=15))
# ## Docstrings + Annotations

# **28.** Quyidagi funksiyaga type annotation va docstring qo‘shing:

# def calculate_area(width, height):
#     return width * height
def calculate_area(width: float, height: float) -> float:
    """Yuzani hisoblovchi funksiya"""
    return width * height

# **29.** `is_valid_email(email)` funksiyasini annotation va docstring bilan yozing.
def is_valid_email(email: str) -> bool:
    "Email tog'riligini tekshirish uchun"
    if "@" in email and "." in email:
        return True
    else:
        return False

print(is_valid_email("shs"))

# **30.** `get_average(numbers)` funksiyasini annotation bilan yozing:

# def get_average(numbers: list[int]) -> float:
#     ...

def get_average(numbers: list[int]) -> float:
    """List elementlarini o'rtachasini hisoblash funksiyasi"""
    if len(numbers)==0:
        return 0.0
    else:
        return sum(numbers)/len(numbers)


# ## Function connection

# **31.** Quyidagi funksiyalarni bir-biri bilan bog‘lang:

# get_numbers()
# filter_even()
# square_numbers()
# calculate_sum()

# Pipeline kabi ishlasin:

# numbers
#    ↓
# even numbers
#    ↓
# squares
#    ↓
# sum


# ## 🔄 Recursive Functions

# **32.** `factorial(n)` funksiyasini **recursion** yordamida yozing.

# factorial(5)
# → 120


# **33.** `countdown(n)` recursive funksiyasini yozing.

# countdown(5)

# 5
# 4
# 3
# 2
# 1


# **34.** `sum_digits(n)` recursive funksiyasini yozing.

# sum_digits(12345)
# → 15


# **35.** `fibonacci(n)` funksiyasini recursion yordamida yozing.

# fibonacci(7)
# → 13


# # 🔴 HARD — 36–50

# ## Decorators / Inner functions

# **36.** `logger` decorator yarating.

# Quyidagi:

# @logger
# def hello():
#     print("Hello")

# chaqirilganda:

# Function hello started
# Hello
# Function hello finished

# chiqsin.


# **37.** `timer` decorator yarating. Funksiya qancha vaqt ishlaganini o‘lchasin.

# Masalan:

# @timer
# def calculate():
#     ...

# Natija:

# calculate took 0.002 seconds


# **38.** `uppercase` decorator yarating.

# @uppercase
# def message():
#     return "hello world"

# Natija:

# HELLO WORLD

# bo‘lsin.


# **39.** `repeat(n)` parametrli decorator yarating.

# @repeat(3)
# def hello():
#     print("Hello")

# Natija:

# Hello
# Hello
# Hello


# **40.** Argument qabul qiladigan decorator yarating:

# @logger
# def add(a, b):
#     return a + b

# Natija:

# Calling add with (10, 20)
# Result: 30

# bo‘lsin.


# ## Decorator + `args` + `*kwargs`

# **41.** Shunday decorator yaratingki, u **istalgan funksiyani** qabul qila olsin:

# @logger
# def test(a, b, c=10):
#     ...

# Decorator `*args` va `**kwargs` orqali argumentlarni ushlasin.


# **42.** `require_positive` decorator yarating.

# Agar funksiyaga berilgan sonlardan biri manfiy bo‘lsa:

# ValueError: numbers must be positive

# chiqsin.


# ## Generators

# **43.** `count_up_to(n)` generatorini yozing.

# count_up_to(5)

# 1
# 2
# 3
# 4
# 5

# `yield` ishlating.


# **44.** `even_numbers(n)` generatorini yozing. `0` dan `n` gacha bo‘lgan juft sonlarni `yield` qilsin.


# **45.** `fibonacci_generator(n)` generatorini yozing.

# 0
# 1
# 1
# 2
# 3
# 5
# 8
# ...


# **46.** `read_lines(text)` generatorini yozing.

# Berilgan string:

# Hello
# Python
# Django
# FastAPI

# bo‘lsa, har bir qatorni alohida `yield` qilsin.


# ## Advanced Generator Methods

# **47.** `send()` ishlatadigan generator yozing.

# Generator foydalanuvchidan kelgan sonni qabul qilib, uning kvadratini qaytarsin.

# Masalan:

# g = calculator()

# next(g)

# g.send(5)
# → 25

# g.send(10)
# → 100


# **48.** `throw()` va `close()` ishlatiladigan generator yarating.

# Generator ichida exception kelganda:

# Error received

# chiqarsin.

# `close()` chaqirilganda esa:

# Generator closed

# chiqsin.


# # 🧠 VERY HARD — 49–50

# **49. Generator Data Pipeline**

# Quyidagi pipeline'ni generatorlar yordamida yarating:

# numbers
#    ↓
# filter_positive
#    ↓
# filter_even
#    ↓
# square
#    ↓
# filter_greater_than_50

# Masalan:

# numbers = [-5, 2, 4, 7, 8, 10, 15]

# Natijada faqat shartlarga mos sonlar chiqsin.

# **Talab:** har bir bosqich alohida generator bo‘lsin.


# **50. Decorator + Generator + Lambda + `*args`/`**kwargs`**

# Mini **data processing system** yarating.

# Sizda:

# users = [
#     {"name": "Ali", "age": 25, "salary": 5000},
#     {"name": "Vali", "age": 17, "salary": 3000},
#     {"name": "Hasan", "age": 30, "salary": 7000},
#     {"name": "Husan", "age": 22, "salary": 4500},
# ]

# Quyidagilarni yarating:

# 1. Generator — userlarni bittadan bersin.
# 2. Lambda — `age >= 18` userlarni filter qilsin.
# 3. Lambda — salary bo‘yicha sort qilsin.
# 4. `args` / `*kwargs` ishlatadigan function yarating.
# 5. Barcha processingni decorator bilan log qiling.
# 6. `send()` yordamida generatorga filter qiymatini yuboring.
# 7. Yakunda faqat kerakli userlarni chiqaring.

# Pipeline taxminan:

# users
#   ↓
# generator
#   ↓
# filter
#   ↓
# lambda
#   ↓
# sort
#   ↓
# decorator
#   ↓
# result

# ### 📊 Qamrov

# | Mavzu | Mashqlar |
# | --- | --- |
# | Functions | 1–9 |
# | `*args` | 10–12, 18–21 |
# | `**kwargs` | 13–15, 19–21 |
# | Default arguments | 6–7, 17 |
# | Keyword-only | 22–23 |
# | Positional-only | 24–27 |
# | Annotations | 28–30 |
# | Function connection | 31 |
# | Recursion | 32–35 |
# | Inner functions | 36–42 |
# | Decorators | 36–42 |
# | Generators | 43–50 |
# | `send()` | 47, 50 |
# | `throw()` / `close()` | 48 |
# | Data pipelines | 49–50 |
# | Lambda | 50 |