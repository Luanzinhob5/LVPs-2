def bonus(lista):
    m_salario = 0
    m_tdc = 0
    i = 0
    mais_tempo_func = []
    while True:
        if i > len(lista) -1:
            break
        for nome, tdc, salario in lista:
            if tdc > m_tdc and salario > m_salario or tdc == m_tdc:
                mais_tempo_func.append((nome,tdc,salario)) 
            i += 1
    for nome, tdc, salario in mais_tempo_func:
            print(f"Funcionario {nome} tem agora o salario de {salario*1.1:.0f}")


def lucro(lista):
    menos_20 = 0
    mais_de_25 = 0
    for custo, venda in lista:
        if (venda - custo) < custo * 1.2:
            menos_20 += 1
        elif (venda - custo) > custo * 1.25:
            mais_de_25 += 1

    print(menos_20)
    print(len(lista)/mais_de_25)
          

def alinhados(t1, t2, t3):
    x1, y1 = t1 
    x2, y2 = t2
    x3, y3 = t3
    calculo = x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)
    return calculo == 0
    