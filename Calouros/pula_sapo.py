def jogo(pulo, altura_cano):
    for i in range(len(altura_cano) - 1):
        #abs = valor absoluto, se o resultado for negativo, ele sempre retorna positivo
        #ex: i = -51; abs(i) = 51
        #if abs(altura[i] - altura[i + 1]) >= pulo:
        if abs(altura_cano[i+1] - altura_cano[i]) > pulo:
            return False
    return True

def main():
    altura_pulo, num_canos  = map(int, input().split())
    altura_canos = list(map(int, input().split()))        
    if jogo(altura_pulo, altura_canos):
        print("YOU WIN")
    else:
        print("GAME OVER")

main()
