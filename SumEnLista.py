def sumar_lista(lista):
    suma = 0 
    for num in  lista:
        suma+=num
    return suma

numeros=[]
for i in range(5):
    valor= int(input("Numero ".format(i+1)))
    numeros.append(valor)

total= sumar_lista(numeros)
total_sum= sum(numeros)
print("La suma con el ciclo es" , total)
print("La suma con sum es ", total_sum)