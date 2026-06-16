def preenche_vetor(vetor):
    while len(vetor)<10:
        vetor.append(float(input()))

def printa_vetor(vetor):
    for i in range(len(vetor)):
        if vetor[i] <= 10:
            print(f'A[{i}] = {vetor[i]}')

def main():
    N=[]
    preenche_vetor(N)
    printa_vetor(N)

main()
