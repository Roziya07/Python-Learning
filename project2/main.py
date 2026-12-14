from buy_sell import buy_product, sell_product
from reports import show_products, show_finance
from history import show_history


def main():
    while True:
        print("\n=== DO'KON BOSHQARUV TIZIMI ===")
        print("1. Barcha mahsulotlarni ko'rish")
        print("2. Mahsulot sotish (Sell)")
        print("3. Mahsulot olib kelish (Buy - Admin)")
        print("4. Operatsiyalar tarixi (History)")
        print("5. Moliyaviy hisobot (Finance - Admin)")
        print("0. Chiqish")

        tanlov = input("Bo'limni tanlang (0-5): ").strip()

        if tanlov == "1":
            show_products()

        elif tanlov == "2":
            category = input("Kategoriya (masalan, Drinks): ").strip()
            product = input("Mahsulot nomi (masalan, Kola): ").strip()
            try:
                quantity = float(input("Miqdor: "))
                sell_product(category, product, quantity)
            except ValueError:
                print("Xato: miqdorni son ko'rinishida kiriting!")

        elif tanlov == "3":
            category = input("Kategoriya (masalan, Drinks): ").strip()
            product = input("Mahsulot nomi (masalan, Kola): ").strip()
            try:
                quantity = float(input("Miqdor: "))
                buy_product(category, product, quantity)
            except ValueError:
                print("Xato: miqdorni son ko'rinishida kiriting!")

        elif tanlov == "4":
            show_history()

        elif tanlov == "5":
            show_finance()

        elif tanlov == "0":
            print("Dastur yakunlandi. Xayr!")
            break

        else:
            print("Noto'g'ri tanlov! 0 dan 5 gacha son kiriting.")


if __name__ == "__main__":
    main()