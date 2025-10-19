from collections import OrderedDict
import random
import matplotlib.pyplot as plt

# Classe LRU (controle de quadros)
class LRUCache:
    def __init__(self, capacidade):
        self.capacidade = capacidade
        self.cache = OrderedDict()

    def acessar(self, pagina):
        hit = pagina in self.cache
        if hit:
            self.cache.move_to_end(pagina)
        else:
            if len(self.cache) >= self.capacidade:
                self.cache.popitem(last=False)
            self.cache[pagina] = None
        return hit


# Simulação com alocação LOCAL
def simulacao_local(processos, quadros_totais):
    n = len(processos)
    base = quadros_totais // n
    sobra = quadros_totais % n
    alocacao = [base + (1 if i < sobra else 0) for i in range(n)]

    faltas = [0] * n
    for i, refs in enumerate(processos):
        cache = LRUCache(alocacao[i])
        for p in refs:
            if not cache.acessar(p):
                faltas[i] += 1
    return faltas, alocacao

# Simulação com alocação GLOBAL
def simulacao_global(processos, quadros_totais):
    n = len(processos)
    indices = [0] * n
    cache = LRUCache(quadros_totais)
    faltas = [0] * n
    proc = 0

    while any(indices[i] < len(processos[i]) for i in range(n)):
        if indices[proc] < len(processos[proc]):
            pagina = processos[proc][indices[proc]]
            if not cache.acessar(pagina):
                faltas[proc] += 1
            indices[proc] += 1
        proc = (proc + 1) % n

    return faltas


# Gerar referência de páginas
def gerar_referencias(tamanho, num_paginas, localidade=0.6):
    refs = []
    conjunto_local = list(range(int(num_paginas * localidade)))
    outras = list(range(int(num_paginas * localidade), num_paginas))
    for _ in range(tamanho):
        if outras and random.random() > 0.85:
            refs.append(random.choice(outras))
        else:
            refs.append(random.choice(conjunto_local))
    return refs

if __name__ == "__main__":
    random.seed(42)

    processos = [
        gerar_referencias(30, 10, 0.7), 
        gerar_referencias(30, 12, 0.5),  
        gerar_referencias(30, 15, 0.4),  
        gerar_referencias(30, 8, 0.8),   
        gerar_referencias(30, 20, 0.3),  
        gerar_referencias(30, 10, 0.6),  
        gerar_referencias(30, 14, 0.65), 
        gerar_referencias(30, 9, 0.75),  
        gerar_referencias(30, 18, 0.35), 
        gerar_referencias(30, 11, 0.55), 
        gerar_referencias(30, 16, 0.45), 
        gerar_referencias(30, 7, 0.85),  
        gerar_referencias(30, 13, 0.5),  
        gerar_referencias(30, 10, 0.7),  
        gerar_referencias(30, 22, 0.25), 
        gerar_referencias(30, 8, 0.8),   
        gerar_referencias(30, 15, 0.4),  
        gerar_referencias(30, 12, 0.6),  
        gerar_referencias(30, 19, 0.3), 
        gerar_referencias(30, 10, 0.65)  
    ]

    quadros = 40
    faltas_local, alocacao_local = simulacao_local(processos, quadros)
    faltas_global = simulacao_global(processos, quadros)

    print("=== SIMULAÇÃO DE ALOCAÇÃO DE MEMÓRIA ===")
    print(f"Total de quadros: {quadros}\n")

    for i, _ in enumerate(processos):
        print(f"Processo P{i+1}:")
        print(f"  Quadros locais: {alocacao_local[i]}")
        print(f"  Faltas Local: {faltas_local[i]}")
        print(f"  Faltas Global: {faltas_global[i]}")
        print()

    total_local = sum(faltas_local)
    total_global = sum(faltas_global)

    print("=== RESUMO GERAL ===")
    print(f"Total de faltas (Local): {total_local}")
    print(f"Total de faltas (Global): {total_global}")
    print(f"Variação: {total_global - total_local}\n")

    processos_nomes = [f"P{i+1}" for i in range(len(processos))]
    x = range(len(processos))
    largura = 0.35

    plt.figure(figsize=(16, 8))
    plt.bar([i - largura/2 for i in x], faltas_local, width=largura, label='Local')
    plt.bar([i + largura/2 for i in x], faltas_global, width=largura, label='Global')
    plt.xticks(x, processos_nomes, rotation=0)
    plt.ylabel("Número de Faltas de Página", fontsize=12)
    plt.xlabel("Processo", fontsize=12)
    plt.title("Comparação: Alocação Local vs Global (LRU)", fontsize=14)
    plt.legend(fontsize=11)
    plt.tight_layout()
    plt.show()
