def busca1(g, orig, dest):
    if orig == dest:
        return [orig] #Retorna true == Retorna 0
    if g[orig][dest] != 0:
        return [(orig, dest)]
    for i in range(len(g[orig])):
        if g[orig][i] != 0:
            caminho = busca1(g, i, dest)            
            if caminho != []:
                return [(orig, i)] + caminho
    return []

#      0 1 2 3 4 5 6 7
#      a b c d e  f g  h 
g = [[0,1,1,0,0,1,0,0], # A 0
       [0,0,0,1,0,0,0,0], # B 1
       [0,0,0,0,0,1,1,0], # C 2
       [0,0,0,0,0,0,0,1], # D 3
       [1,0,0,0,0,0,0,1], # E 4
       [0,0,0,0,0,0,0,1], # F 5
       [0,0,0,0,0,0,0,0], # G 6
       [0,0,0,0,0,0,0,0]] # H 7

def transforma(caminho):
    L = []
    for orig, dest in caminho:
        L.append((chr(orig + ord('A')), chr(dest + ord('A'))))
    return L

orig = input('origem: ')
orig = ord(orig) - ord('A')
dest = input('destino: ')
dest = ord(dest) - ord('A')

#CONEXAO DIRETA, SÓ VERIFICA CAMINHOS A -> B e nao A->B->C
'''if g[orig][dest] !=0:
    print(orig, dest, g[orig][dest], ' sim')
else:
    print(orig, dest, g[orig][dest], ' nao')'''

caminho = busca1(g, orig, dest)
caminho = transforma(caminho)
print(caminho)
print(caminho)
