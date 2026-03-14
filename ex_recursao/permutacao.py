def perms(l):

    if len(l) <= 1:
        return [l]

    lista_perms = []

    for i in range(len(l)):
        elemento_principal = l[i]
        
        resto_lista = l[:i] + l[i+1:]

        proximas_perms = perms(resto_lista)

        for p in proximas_perms:
            lista_perms.append([elemento_principal] + p)

    return lista_perms

print(perms(["1","2","3","4"]))