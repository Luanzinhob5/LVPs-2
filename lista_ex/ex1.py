def regressiva():
    return [numero for numero in range(100, 0, -2)]


def metade():
    lista = []
    for i in range(10):
        entrada = int(input())
        lista.append(entrada/2)
    print(lista)


def leitura(n):
    return [ numero for numero in range(n+1)]


def ocorrencias(lista, elemento):
    ocorrencia = 0
    for numero in lista:
        if numero == elemento:
            ocorrencia += 1
    return ocorrencia


def maximo(lista):
    return max(lista)


def posc_max(lista):
    for i in lista:
        if i == max(lista):
            return i
        

def inverter(lista):
    nova_lista = []
    for elemento in range(1, len(lista) +1):
        nova_lista.append(lista[-elemento])

    return nova_lista
        
        

def fibonacci(n):
    lista = []
    s = 1
    el_ant = 0
    lista.append(s)
    while True:
        if s > n:
            break
        lista.append(s)
        s += lista[el_ant]
        el_ant += 1
    return lista



def ordenadas_abscissas(ord, absc):
    for num in ord:
        if num % 2 == 0:
            ord_par += 1
    for num in absc:
        if num % 2 != 0:
            absc_impar += 1

    if ord_par >= absc_impar:
        print(sum(ord))
    else:
        print(sum(absc))


def k_multiplos(k, n):
    return [n * num for num in range(1,k)]






