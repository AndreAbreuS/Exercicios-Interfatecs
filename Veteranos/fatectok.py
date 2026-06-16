g = {'aldo': ['beto', 'drica'],
     'beto': ['aldo', 'cris', 'ella'],
     'cris': ['beto'],
     'drica':['aldo', 'ella'],
     'ella': ['drica', 'beto', 'fran', 'gigi'],
     'fran': ['ella'],
     'gigi' : ['ella'],
     'isa': ['katy'],
     'katy': ['isa']}

def busca1(g, orig, dest, visitados=[]):
    if orig == dest:
        return [orig] 
    if dest in g[orig]:
        return [(orig, dest)]
    visitados.append(orig)
    for conexao in g[orig]):
        if conexao not in visitados:
            caminho = busca1(g, conexao, dest)            
            if caminho != []:
                return [(orig, conexao)] + caminho
    return []

def busca(g, orig, dest): #wrapper
    return busca1(g,orig,dest, [])
