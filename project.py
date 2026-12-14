database = {
    "Drinks (piece)": {
        "Kola": 142, "Pepsi": 154, "Fanta": 145, "Sayhun": 214, "Smile": 124
    },
    "Vegetables (kg)": {
        "Carrot": 1548.6, "Potatoes": 2156.2, "Onion": 1254.4, "Eggplant": 125
    },
    "Cereal-products (kg)": {
        "Rice": 4587, "Wheat": 3254.4, "Peas": 968, "Mosh": 658, "Bean": 859.2, "Corn": 1454
    },
    "Fruits (kg)": {
        "Banana": 125, "Apple": 457.7, "Apelsin": 786, "Apricot": 456
    },
    "Snacks (piece)": {
        "Chips": 300, "Chocolate": 500, "Candy": 700
    },
    "Dairy-products (kg)": {
        "Milk": 2000, "Cheese": 300, "Yogurt": 500
    },
    "Bakery-products (piece)": {
        "Bread": 200, "Croissant": 150, "Bagel": 100
    },
    "Meat (kg)": {
        "Beef": 500, "Chicken": 800, "Pork": 300
    },
    "Frozen-food (kg)": {
        "Fish": 400, "Shrimp": 600, "Pizza": 200
    },
    "Condiments (piece)": {
        "Salt": 500, "Pepper": 300, "Ketchup": 400
    },
    "Cleaning-products (piece)": {
        "Soap": 200, "Detergent": 300, "Bleach": 150
    }
}
came={}
left={}
#introduction
print("Assalomu alaykum. Elektron dokonimizga xush kelibsiz!".center(120))
while True:
        choose=int(input(("Bo'limni tanlang. Add(1),Sell(2),Report(3), Ortga(0):")))
        if choose==1:
            print("Siz hozir Add bo'limidasiz!".center(120))
            p_type=input("Mahsulot turini kiriting:")
            
            while True:
                p_unit=int(input('Mahsulot birligini kiriting: kg(1)/piece(2):'))   

                if p_unit==1:
                    p_type+=" (kg)"
                    break
                elif p_unit==2:
                    p_type+=" (piece)"
                    break
                else:
                    print("xatolik")
              
            p_name=input("Mahsulot nomi: ")
            p_amount=float(input("Miqdorini kiriting: "))

            if "piece" in p_type:
                  p_amount=int(p_amount)

            if p_type not in database.keys():
                   database[p_type]={p_name:p_amount}
                   

            elif   p_name not in database.get(p_type):
                  database[p_type][p_name] = p_amount

            else:
                            database[p_type][p_name] += p_amount
            if p_name in came:
                came[p_name] += p_amount
            else:
                came[p_name] = p_amount
            print("Mahsulotlar muvaffaqiyyatli qo'shildi!")
  
          
        elif choose==2:
                print("Siz hozir Sell bo'limidasiz!".center(120))
                p_type=input("Mahsulot turini kiriting:")
                while True:
                                p_unit=int(input('Mahsulot birligini kiriting: kg(1)/piece(2):'))   
                
                                if p_unit==1:
                                    p_type+=" (kg)"
                                    break
                                elif p_unit==2:
                                    p_type+=" (piece)"
                                    break
                                else:
                                    print("xatolik")
                p_name=input("Mahsulot nomi: ")
                if p_type in database.keys() and p_name in database.get(p_type):
                                ps_amount=float(input(f"Do'konda {database[p_type][p_name]} ta mahsulot bor. Qancha sotasiz? "))  
                                if "piece" in p_type:
                                    ps_amount=int(ps_amount)
                                if ps_amount<=database[p_type][p_name]:
                                    database[p_type][p_name] -= ps_amount
                                    if p_name in left:
                                        left[p_name] += ps_amount
                                    else:
                                         left[p_name] = ps_amount
                                    print("Mahsulotlar sotildi!")

                                else:
                                       print("yetarli emas")


                else:
                    print("bunday mahsulot yoq")  



        elif choose==3:
                print("Siz hozir Report bo'limidasiz".center(120))
                print("Siz hisobotlarni olish uchun admin ekanligingizni tasdiqlashingiz kerak!")

                while True:
                        a=input("Loginingizni kiriting:")
                        b=input("Parolni kiriting:")
                        if a=="admin" and b=="parolyoq123":
                            print("Tasdiqlandi!")
                            break
                        else:
                            print("Xatolik qayta sinab ko'ring!")
                while True:

                    a=int(input("Tanlang:sotilganlar(1)/keltirilganlar(2)/barcha mahsulotlar(3):"))
                    if a==1:
                        print(f'bugun sotilganlar:\n {left}')
                    elif a==2:
                        print(f"bugun kelganlar: \n {came}")
                    elif a==3:
                          print(f'Hozirgi holat:\n{database}')
                    else:
                          print("Xatolik qayta uruning!")
                         
                    
                        
                
        elif choose==0:
             break 
        else:
                print("xatolik")
           

