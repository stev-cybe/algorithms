# Cel mai mare număr dintr-o listă de numere reale
def find_biggest(array):
    if not array:
        return None
    biggest = array[0]
    for num in array:
        if num > biggest:
            biggest = num
    return biggest

print(find_biggest([]))  # Output: 5.0


def cmmdc_iterativ(a, b):
    while b != 0:
        a, b = b, a % b  # schimbăm valorile
    return a


# Exemplu de test
print(cmmdc_iterativ(12, 18))  # Rezultat: 6


def cmmdc_recursiv(a, b):
    if b == 0:
        return a
    return cmmdc_recursiv(b, a % b)


# Exemplu de test
print(cmmdc_recursiv(12, 18))  # Rezultat: 6

def binary_search(lista, x):
    st, dr = 0, len(lista) - 1
    while st <= dr:
        mij = (st + dr) // 2
        if lista[mij] == x:
            return mij # Element găsit
        elif lista[mij] < x:
            st = mij + 1
        else:
            dr = mij - 1
        return -1 # Elementul nu există




# Exemplu de test
numere = [1, 3, 5, 7, 9, 11, 13]
print(binary_search(numere, 7)) # Rezultatul: 3
