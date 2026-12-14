history=[]


def add_history(act_t, product, quantity, total):
    record={"type":act_t ,"product":product, "quantity":quantity,"total":total}
    history.append(record)

def history_generator():
    for i in history:
        yield i

def show_history():
    if not history:
        print("Tarix bo'sh")
    else:
        for m in history_generator():
            print(f"{m['type']}, {m['product']}, miqdori: {m['quantity']}, Jami:{m['total']}")

    