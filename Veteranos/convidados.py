#ENUNCIADO DO PROBLEMA:
'''Mariana e Lucas estão prestes a casar! Após toda a felicidade decorrente da decisão, os noivos iniciaram os preparativos para o evento. 
Dentre as tarefas, uma das mais importantes é a entrega dos convites.

Como Mariana e Lucas possuem diversas pessoas queridas, inclusive algumas em comum, 
decidiram que cada um elaboraria sua própria lista de convidados e ambas seriam combinadas para formar a lista final, 
de modo a não haver convites duplicados.

Você, um dos prováveis convidados para a cerimônia, 
decidiu dar como presente de casamento um programa que receberá como entrada os nomes dos convidados dos noivos e, no final, exibirá:

  (a) A lista final de convidados;

  (b) A lista com os que foram convidados apenas pela noiva;

  (c) A lista com os que foram convidados apenas pelo noivo;

  (d) A lista com os que foram convidados por ambos e;

  (e) A lista com os que foram convidados por apenas um deles.

Sabendo que os noivos elaboraram a lista de convidados separadamente, pode ocorrer de, 
ao combinarem as listas, inserirem nomes duplicados no programa. 
Por Mariana e Lucas estarem tão ocupados com outros preparativos, também é possível que, por distração,
coloquem nomes duplicados na própria lista! Seu programa deve estar preparado para não duplicar os convites mesmo nessas situações.

Note que os nomes dos convidados serão inseridos no programa de modo arbitrário, sem qualquer ordenação prévia e sempre associados a um dos noivos. 
Entretanto, para facilitar a vida do casal, seu programa deverá exibir os convidados de cada lista em ordem alfabética.
'''

#ENTRADA:
'''
A entrada será composta por zero ou mais linhas, em que cada linha é formada por um par de valores (X;Y) onde X representa o nome do convidado
(somente letras minúsculas do alfabeto latino sem acentuação e espaços) e Y representa quem o convidou, 
podendo Y ser "noivo" ou "noiva" (sem aspas e em minúsculo). A entrada é finalizada com a leitura da palavra "ACABOU" (em maiúsculo e sem aspas).
'''

#SAIDA:
'''
A saída deverá corresponder ao que foi informado na descrição do problema e formatada conforme os casos de teste de exemplo. 
Tome cuidado com os títulos das listas apresentadas pelo programa e com os vinte hifens usados como borda para cada título. 
Também observe que ENTRE as listas existe um asterisco, mas não após a última.
'''

#Metodos usados: Listas, Conjuntos e List Comprehension

def pega_convites(do_noivo, da_noiva):
    convite = input()
    while convite != "ACABOU":
        convidado, noivo = convite.split(';')
        if noivo == 'noivo':
            do_noivo.add(convidado)
        else:
            da_noiva.add(convidado)
        convite = input()
    return do_noivo, da_noiva

def lista_final(x, y):
    print('--------------------')
    print('LISTA FINAL')
    print('--------------------')
    uniao = x|y
    conjunto_total = [i for i in uniao]
    conjunto_total.sort()
    if len(conjunto_total) > 0:
        for i in conjunto_total:
            print(i)
    print('*')

def ela_convidou(x, y):
    print('--------------------')
    print('APENAS NOIVA')
    print('--------------------')
    diferenca = y-x
    conjunto_total = [i for i in diferenca]
    conjunto_total.sort()
    if len(y) > 0:
        for i in conjunto_total:
            print(i)
    print('*')

def ele_convidou(x, y):
    print('--------------------')
    print('APENAS NOIVO')
    print('--------------------')
    diferenca = x-y
    conjunto_total = [i for i in diferenca]
    conjunto_total.sort()
    if len(x) > 0:
        for i in conjunto_total:
            print(i)
    print('*')

def os_dois_convidaram(x,y):
    print('--------------------')
    print('POR AMBOS')
    print('--------------------')
    interseccao = x & y
    conjunto_total = [i for i in interseccao]
    conjunto_total.sort()
    if len(conjunto_total) > 0:
        for i in conjunto_total:
            print(i)
    print('*')

def so_um_deles(x,y):
    print('--------------------')
    print('POR APENAS UM DELES')
    print('--------------------')
    dif_sim = x^y
    conjunto_total = [i for i in dif_sim]
    conjunto_total.sort()
    if len(conjunto_total) > 0:
        for i in conjunto_total:
            print(i)

def saida(pelo_noivo, pela_noiva):
    lista_final(pelo_noivo, pela_noiva)
    ela_convidou(pelo_noivo, pela_noiva)
    ele_convidou(pelo_noivo, pela_noiva)
    os_dois_convidaram(pelo_noivo, pela_noiva)
    so_um_deles(pelo_noivo, pela_noiva)
    


def main():
    lista_noivo=set()
    lista_noiva=set()
    pelo_noivo, pela_noiva= pega_convites(lista_noivo, lista_noiva)
    saida(pelo_noivo, pela_noiva)

main()