#Faça um programa que leia um valor T e preencha um vetor N[1000] com a sequência
# de valores de 0 até T-1 repetidas vezes, conforme exemplo abaixo. Imprima o vetor N.
t = int(input())
n = 0
T = 0
while n < 1000:
    print(f'N[{n}] = {T}')
    T+= 1
    n+=1
    if T == t:
        T = 0
