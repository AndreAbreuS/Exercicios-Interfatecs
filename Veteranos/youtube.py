def calcula_bonus(youtubers, tem_premium, naotem):
    lista_bonus=[]
    for nome, inscritos, monetizacao, premium in youtubers:
        if premium == 'sim':
            bonus = ((inscritos//1000)* tem_premium) +monetizacao
        else:
            bonus = ((inscritos//1000)* naotem) + monetizacao
        lista_bonus.append([nome, bonus])
    return lista_bonus

def exibir(resultado):
    print('-'*5)
    print('BÔNUS')
    print('-'*5)
    for nome, bonus in resultado:
        print(f'{nome}: R$ {bonus:.2f}')

def main():
    canais=[]
    qtde = int(input())
    for i in range(qtde):
        entrada=input()
        nome, inscritos, monetizacao, premium = entrada.split(';')
        canais.append([nome, int(inscritos), float(monetizacao), premium])
    X=float(input())
    Y=float(input())
    result = calcula_bonus(canais, X, Y)
    exibir(result)

main()
