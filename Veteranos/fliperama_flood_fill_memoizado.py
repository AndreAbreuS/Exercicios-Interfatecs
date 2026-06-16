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
        fliperama.append(tuple(linha))
    return tuple(fliperama)

def maximo(fliperama, L, C, memo={}):
    if eh_base(L, C, fliperama):
        return fliperama[L][C]
    else:
        if (L, C) not in memo:
            Le, Ce = esquerda(L, C)
            max_esq = maximo(fliperama, Le, Ce)

            Ld, Cd = direita(L, C)
            max_dir = maximo(fliperama, Ld, Cd)

            memo[(L, C)] = fliperama[L][C] + max(max_esq, max_dir)

        return memo[(L, C)]

def minimo(fliperama, L, C, memo={}):
    if eh_base(L, C, fliperama):
        return fliperama[L][C]
    else:
        #O fliperama nao foi passado como parametro no MEMO pois ele sempre é o mesmo, e tirá-lo da
        #chave economiza tempo e espaço de memoria
        if (L, C) not in memo:
            Le, Ce = esquerda(L, C)
            min_esq = minimo(fliperama, Le, Ce)

            Ld, Cd = direita(L, C)
            min_dir = minimo(fliperama, Ld, Cd)

            memo[(L, C)] = fliperama[L][C] + min(min_esq, min_dir)

        return memo[(L, C)]
    
def main():
    qtd_niveis = int(input())
    fliperama = constroi(qtd_niveis)
    m1 = maximo(fliperama, 0, 0)
    m2 = minimo(fliperama, 0, 0)
    print(f'maximo: {m1}')
    print(f'minimo: {m2}')
main()
