bissextos = []
comeco = int(input())
fim = int(input())
cont =0

while comeco <= fim:
    
    if comeco % 100 == 0 and not(comeco % 400 == 0):
        comeco += 1
        
    if comeco % 4 == 0:
        bissextos.append(comeco)
        cont += 1
    comeco += 1


for i in bissextos:
    print(i)

print(f'bissextos: {cont}')
