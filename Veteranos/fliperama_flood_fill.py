def esquerda(L, C):
    return (L+1, C)

def direita(L, C):
    return (L, C+1)

def eh_base(L, C, fliperama):
    return C == len(fliperama[L])-1

def constroi(qtd_niveis):
    fliperama = []
    for _ in range(qtd_niveis):
        linha = map(int, input().split())
        fliperama.append(list(linha))
    return fliperama

def maximo(fliperama, L, C):
    if eh_base(L, C, fliperama):
        return fliperama[L][C]
    else:
        Le, Ce = esquerda(L, C)
        max_esq = maximo(fliperama, Le, Ce)

        Ld, Cd = direita(L, C)
        max_dir = maximo(fliperama, Ld, Cd)

        return fliperama[L][C] + max(max_esq, max_dir)

def minimo(fliperama, L, C):
    if eh_base(L, C, fliperama):
        return fliperama[L][C]
    else:
        Le, Ce = esquerda(L, C)
        min_esq = minimo(fliperama, Le, Ce)

        Ld, Cd = direita(L, C)
        min_dir = minimo(fliperama, Ld, Cd)

        return fliperama[L][C] + min(min_esq, min_dir)
    
def main():
    qtd_niveis = int(input())
    fliperama = constroi(qtd_niveis)
    m1 = maximo(fliperama, 0, 0)
    m2 = minimo(fliperama, 0, 0)
    print(f'maximo: {m1}')
    print(f'minimo: {m2}')
main()
