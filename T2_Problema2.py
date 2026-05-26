"""

Hacer una función recursiva en Python que pedirá una lista, una posición inicial PI, 
una posición final PF y retornará la suma de los N números entre esas posiciones.

"""

lst = [12,45,8,16,36,85,6,1,94,5]


def recursiva(lst, inicial, final):
    if inicial > final:
        return 0
    return lst[inicial] + recursiva(lst,inicial+1,final)


pos_ini = 0
pos_fin = 2


resultado = recursiva(lst,pos_ini,pos_fin)
print("La suma es: ", resultado)