def f(a):
    if str.isnumeric(a):
        if a=="0":
            return "ZeroDivisionError"
        else:
            a=float(a)
            b= 100/a
            return b
    else:
        return "ValueError"
c=input("Введите делитель: ")
print(f(c))
