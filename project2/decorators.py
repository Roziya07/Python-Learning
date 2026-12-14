def auth_decorator(func):
    def wrapper(*args, **kwargs):
        parol = input("Admin parolini kiriting: ")
        if parol == "1234":
            return func(*args, **kwargs)
        else:
            print("Parol noto'g'ri! Ruxsat yo'q.")
    return wrapper


def validate_decorator(func):
    def wrapper(*args, **kwargs):
        for arg in args:
            if isinstance(arg, (int, float)) and arg <= 0:
                print("Xato: son 0 dan katta bo'lishi kerak!")
                return
        return func(*args, **kwargs)
    return wrapper