def fatorial(n:int):
    calculo = n
    for i in range(1, n):
        calculo *= (n - i)
    return calculo


def combinacao(n:int, p:int):
    return fatorial(n) / (fatorial(p) * fatorial(n-p))



def multiplos(n, k):
    i = 1
    while i < n:
        print(i * k)
        i += 1


def divisor(x, y):
    return y % x == 0

def divisores(k):
    for i in range(1,k + 1):
        if divisor(i,k):
            print(i)

def mdc(m, n):
    calc = n 
    if m > n:
        calc = m
    for i in range(calc + 1, 1 , -1):
        if divisor(i,m) and divisor(i,n):
            print(i)
            return
        
def primo(x):
    for i in range(2, x - 1):
        if x % i == 0:
            return False
    return True


def imprime_primos(k):
    for i in range(1,k +1):
        if primo(i):
            print(i)
    return
        
def dama(x,y,m,n):
    if x == m and y == n:
        print(0)
    elif x == m or y == n or abs(x - m ) == abs(y - n):
        print(1)
    else:
        print(2)


def acerola(n, f):
    l = f * 0.05
    print(f"{l / n:.2f}")
    return


def alarme_despertador(h_atual, min_atual, h_alarme, min_alarme):
    tempo_total = abs(((h_atual + min_atual) - (h_alarme + min_alarme)) * 60) 
    if h_atual < h_alarme:
        print(tempo_total)
    elif (h_atual + min_atual) > (h_alarme + min_alarme):
        print(((24 * 60) -  (min_atual + (h_atual * 60))) + (h_alarme * 60) + min_alarme)
