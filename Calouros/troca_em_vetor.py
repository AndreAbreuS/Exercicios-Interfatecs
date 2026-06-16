def preenche_vetor(vetor):
    while len(vetor)<10:
        vetor.append(int(input()))

def troca_valor(vetor):
    for i in range(10):
        vetor[i], vetor[19 - i] = vetor[19 - i], vetor[i]
    

def printa_vetor(vetor):
    for i in range(len(vetor)):
        print(f'N[{i}] = {vetor[i]}')

def main():
    N=[]
    preenche_vetor(N)
    troca_valor(N)
    printa_vetor(N)

main()
