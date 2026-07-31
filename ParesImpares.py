def contar_pares_impares(numeros):
    pares=0
    IMpares=0
    for num in numeros:
        if num  % 2 ==0:
            pares+=1
        else:
            IMpares+=1
    return pares, IMpares
numeros = []
for i in range (10):
    num = int(input("Numero ".format(i+1)))
    numeros.append(num)

p, i = contar_pares_impares(numeros)
print("Pares ",p)
print("ImPares ",i)
