#OTIMIZACAO = DE CAUDA: ULTIMA COISA A SE FAZER É A RECURSAO E APOS A CHAMADA NAO HÁ OUTRAS OPERACOES NA FUNCAO (CONSOME TEMPO)
#MEMOIZACAO = REDUNDANTE: QUANDO A DECOMPOSICAO RECURSIVA DO PROBLEMA PRODUZ VARIOS SUBPROBLEMAS REPETIDOS (CONSOME ESPAÇO)

'''def quadri(n, memo={}):
    if n < 5:
        return n-1
    else:
        if n not in memo: 
            #O quadri(3) ta sendo calculado varias vezes numa funcao de cauda normal, com a memoizacao,
            #o resultado de quadri(3) guardado ao precisaria ser calculado novamente depois
            memo[n] = quadri(n-1) + quadri(n-2) + quadri(n-3) + quadri(n-4)
        return memo[n]

def qn(n): #wrapper, pra funcao funcionar com numeros grandes
    for i in range(500, n+1, 500):
        quadri(i)
    return quadri(n)

def main():
    n = int(input())
    print(qn(n))

main()
'''

#CODIGO DE TRIANGULO ALFABETICO
def tri(n):
    letra = chr(n+64)
    if n == 1:
        print(letra*n)
    else:
        tri(n-1)
        print(letra*n)

i = int(input())
tri(i)