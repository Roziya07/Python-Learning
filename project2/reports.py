from database import product_generator, finance
from decorators import auth_decorator


def show_products():
    print("\n--- BARCHA MAHSULOTLAR ---")
    for category, name, data in product_generator():
        print(
            f"[{category}] {name} | "
            f"Qoldiq: {data['quantity']} {data['unit']} | "
            f"Narx: {data['sell_price']} so'm | "
            f"Sotilgan: {data['sold']} {data['unit']}"
        )


@auth_decorator
def show_finance():
    print("\n--- MOLIYAVIY HISOBOT ---")
    print(f"Tushum (Income):  {finance['income']} so'm")
    print(f"Xarajat (Expense): {finance['expense']} so'm")
    print(f"Foyda (Profit):   {finance['profit']} so'm")