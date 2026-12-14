from database import default_database, finance
from history import add_history
from decorators import auth_decorator, validate_decorator

@auth_decorator
@validate_decorator
def buy_product(category, product_name, quantity):
    if category not in default_database or product_name not in default_database[category]:
        print("Bunday kategoriya yoki mahsulot bazada topilmadi!")
        return

    product = default_database[category][product_name]
    product["quantity"] += quantity

    total = product["buy_price"] * quantity
    finance["expense"] += total
    finance["profit"] = finance["income"] - finance["expense"]

    add_history("buy", product_name, quantity, total)
    print(f"{product_name} ({quantity} {product['unit']}) sotib olindi. Xarajat: {total} so'm")


@validate_decorator
def sell_product(category, product_name, quantity):
    if category not in default_database or product_name not in default_database[category]:
        print("Bunday kategoriya yoki mahsulot bazada topilmadi!")
        return

    product = default_database[category][product_name]
    if product["quantity"] < quantity:
        print(f"Yetarli mahsulot yo'q! Omborda bor: {product['quantity']} {product['unit']}")
        return

    product["quantity"] -= quantity
    product["sold"] += quantity

    total = product["sell_price"] * quantity
    finance["income"] += total
    finance["profit"] = finance["income"] - finance["expense"]

    add_history("sell", product_name, quantity, total)
    print(f"{product_name} ({quantity} {product['unit']}) sotildi. Tushum: {total} so'm")