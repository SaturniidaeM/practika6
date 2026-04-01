def lucky(tic):
    if len(tic)%2==0:
        kol=len(tic)//2
        tic1=tic[:kol]
        tic2=tic[kol:]
        answ1=0
        answ2=0
        for i in tic1:
            i=int(i)
            answ1=answ1+i
        for i in tic2:
            i = int(i)
            answ2 = answ2 + i
        if answ1 ==answ2:
            return True
        else:
            return False
    else:
        return ("Длина номера не чётная")
b=str(input("Введите номер билета: "))
print(lucky(b))
