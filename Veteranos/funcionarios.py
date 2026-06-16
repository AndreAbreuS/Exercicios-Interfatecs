def maior_campo(tabela, indice_campo, formato=''): #'.2f'
    maior = 0
    for registro in tabela:
        tamanho = len(f'{registro[indice_campo]:{formato}}')
        if tamanho > maior:
            maior = tamanho
    return maior

def cumpriu_meta(meta):
    if meta:
        return '😁'
    else:
        return '🥺'
 
def exibe_funcionarios(funcionarios):
    colunas_nome = maior_campo(funcionarios, 0)
    colunas_salario = maior_campo(funcionarios, 1, '.2f')
    colunas_tempo = maior_campo(funcionarios, 2)
    colunas_meta = maior_campo(funcionarios, 3)
    cabecalho = (f'{"NOME":^{colunas_nome}} | ' + 
                 f'{"SALÁRIO":^{3 + colunas_salario}} | ' + 
                 f'{"TEMPO":^{5 + colunas_tempo}} | ' + 
                 f'{"META":^{colunas_meta}}')
    borda = len(cabecalho)
    print('-' * borda)
    print(cabecalho)
    print('-' * borda) 
    for nome, salario, tempo, meta in funcionarios:
        print(f'{nome:{colunas_nome}} | ' +
              f'R$ {salario:{colunas_salario}.2f} | ' +
              f'{tempo:0{colunas_tempo}} anos | ' +
              f'{cumpriu_meta(meta):^4}')
    print('-' * borda)
 
def exibe_bonus(bonus):
    colunas_nome = maior_campo(bonus, 0)
    colunas_bonus = maior_campo(bonus, 1, '.2f')
    cabecalho = (f'{"NOME":^{colunas_nome}} | ' + 
                 f'{"BÔNUS":^{3 + colunas_bonus}}')
    borda = len(cabecalho)
    print('-' * borda)
    print(cabecalho)
    print('-' * borda) 
    for nome, valor_bonus in bonus:
        print(f'{nome:{colunas_nome}} | ' +
              f'R$ {valor_bonus:{colunas_bonus}.2f}')
    print('-' * borda)
 
def cria_funcionarios():
    funcionarios = []
    entrada = input()
 
    while entrada != '':
        nome, salario, tempo, meta = entrada.split(';')
        salario = float(salario)
        tempo = int(tempo)
        meta = (meta == 'sim')
        funcionarios.append([nome, salario, tempo, meta])
        entrada = input()
 
    return funcionarios
 
def cria_bonus(funcionarios):
    bonus = []
    for nome, salario, tempo, meta in funcionarios:
        valor = salario + (0.05 * tempo * salario)
        if meta: valor += 0.10*valor
        bonus.append([nome, valor])
    return bonus
 
def main():
    funcionarios = cria_funcionarios()
    exibe_funcionarios(funcionarios)
    bonus = cria_bonus(funcionarios)
    exibe_bonus(bonus)
 
main()