data = input()
dia, mes, ano = data.split('/')
num = int(dia) + int(mes) + int(ano)
if num % 2 == 0:
    n = 'par'
else:
    n = 'impar'
print(n)
