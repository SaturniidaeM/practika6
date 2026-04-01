def magic(data):
    a=data.split(".")
    d=int(a[0])
    m=int(a[1])
    y=str(a[2])
    y=int(y[-2:])
    if d*m == y:
        return True
    else:
        return False
b =str(input("Введите дату для проверки: "))
print(magic(b))
