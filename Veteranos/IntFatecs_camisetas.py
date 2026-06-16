def lucro_maximo(qtd, t1, L1, t2, L2, t3, L3, memo={}):
    if qtd < min ([t1, t2, t3]):
        return 0
    else:
        if (qtd, t1, L1, t2, L2, t3, L3) not in memo:
            
            if qtd >= t1:
                cenario_1 = L1 + lucro_maximo(qtd-t1, t1, L1, t2, L2, t3, L3)
            else:
                cenario_1 = 0

            if qtd >= t2:
                cenario_2 = L2 + lucro_maximo(qtd-t2, t1, L1, t2, L2, t3, L3)
            else:
                cenario_2 = 0

            if qtd >= t3:
                cenario_3 = L3 + lucro_maximo(qtd-t3, t1, L1, t2, L2, t3, L3)
            else:
                cenario_3 = 0

            memo[(qtd, t1, L1, t2, L2, t3, L3)] = max([cenario_1, cenario_2, cenario_3])
            
        return memo[(qtd, t1, L1, t2, L2, t3, L3)]

def main ():
    qtd_tec = int(input())
    t1, L1 = map(int, input().split())
    t2, L2 = map(int, input().split())
    t3, L3 = map(int, input().split())
    print(lucro_maximo(qtd_tec, t1, L1, t2, L2, t3, L3))

main()
