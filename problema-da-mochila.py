#%%
# ============================================================
# Problema da Mochila 0-1 com restrições extras
# ============================================================
# Cenário: equipe de campo com 1 mochila (40kg máx, 70L máx)
# Objetivo: selecionar itens binários (0 ou 1) para maximizar
#  - número de itens OU utilidade total
# Restrições:
#  - Peso máximo
#  - Volume máximo
#  - Incompatibilidade: Câmera x Kit de ferramentas
#  - Dependência: se levar barraca, precisa levar saco de dormir OU jaqueta
# ============================================================

import pandas as pd
from pulp import LpMaximize, LpProblem, LpVariable, lpSum, PULP_CBC_CMD

# ============================================================
# 1. Dados do problema
# ============================================================
items = [
    'Kit de Primeiros Socorros','Purificador portátil','Corda 30m',
    'Barraca 2p','Saco de dormir','Fogareiro','Panelas leve',
    'Água 5 L','Comida Liofilizada','Power Bank Solar',
    'Lanterna','Jaqueta térmica','GPS','Bota reserva',
    'Câmera','Kit de ferramentas','Luvas'
]

peso_kg = [3,7,5,12,6,4,3,5,4,2,1,4,2,5,3,6,2]
utilidade = [22,55,35,95,50,40,28,30,45,26,14,36,24,33,22,44,12]

# Volume (suposição: em litros, valores fictícios — substitua se tiver dados reais)
volume_l = [4,6,5,15,10,5,4,6,5,3,2,5,2,6,4,6,2]

# DataFrame para visualização
df = pd.DataFrame({
    "Item": items,
    "Peso (kg)": peso_kg,
    "Volume (L)": volume_l,
    "Utilidade": utilidade
})

print("=== Itens disponíveis ===")
print(df)
#%%
# ============================================================
# 2. Função para resolver o modelo ILP
# ============================================================
def solve_knapsack(objective="count", 
                   peso_max=40, volume_max=70, 
                   fix_barraca=None, valor_agua=None):
    """
    Resolve o problema da mochila 0-1 com restrições extras.
    
    Params:
      objective: "count" (max nº de itens) ou "utility" (max utilidade)
      peso_max: capacidade em kg
      volume_max: capacidade em L
      fix_barraca: se 1, obriga barraca a entrar; se 0, obriga a não entrar
      valor_agua: se definido, substitui valor de utilidade da Água 5L
      
    Return:
      dict com itens escolhidos, peso total, volume total, valor objetivo
    """
    
    n = len(items)
    
    # Variáveis de decisão binárias (0 ou 1)
    x = [LpVariable(f"x{i}", lowBound=0, upBound=1, cat="Binary") for i in range(n)]
    
    # Modelo
    model = LpProblem("Mochila", LpMaximize)
    
    # Objetivo
    if objective == "count":
        model += lpSum(x), "Maximizar número de itens"
    else:
        # se valor da água alterado, ajusta
        util = utilidade.copy()
        if valor_agua is not None:
            idx_agua = items.index("Água 5 L")
            util[idx_agua] = valor_agua
        model += lpSum(util[i]*x[i] for i in range(n)), "Maximizar utilidade"
    
    # Restrição peso
    model += lpSum(peso_kg[i]*x[i] for i in range(n)) <= peso_max
    
    # Restrição volume
    model += lpSum(volume_l[i]*x[i] for i in range(n)) <= volume_max
    
    # Incompatibilidade: Câmera (14) + Kit ferramentas (15) <= 1
    model += x[14] + x[15] <= 1
    
    # Dependência: se barraca (3) = 1 → saco dormir (4) ou jaqueta (11) = 1
    model += x[3] <= x[4] + x[11]
    
    # Fixar barraca se solicitado
    if fix_barraca is not None:
        model += x[3] == fix_barraca
    
    # Resolver
    model.solve(PULP_CBC_CMD(msg=0))
    
    # Itens escolhidos
    escolhidos = [items[i] for i in range(n) if x[i].value() == 1]
    peso_total = sum(peso_kg[i] for i in range(n) if x[i].value() == 1)
    vol_total = sum(volume_l[i] for i in range(n) if x[i].value() == 1)
    
    return {
        "itens": escolhidos,
        "peso_total": peso_total,
        "volume_total": vol_total,
        "valor_objetivo": model.objective.value()
    }
#%%
# ============================================================
# 3. Testes do modelo
# ============================================================
print("\n=== Baseline: max nº itens, 40kg, 70L ===")
res = solve_knapsack(objective="count")
print(res)

print("\n=== Max utilidade (40kg, 70L) ===")
res2 = solve_knapsack(objective="utility")
print(res2)

print("\n=== Sensibilidade: capacidade 36kg ===")
res3 = solve_knapsack(objective="count", peso_max=36)
print(res3)

print("\n=== Sensibilidade: capacidade 44kg ===")
res4 = solve_knapsack(objective="count", peso_max=44)
print(res4)

print("\n=== Sensibilidade: água com +20% valor utilidade ===")
agua_idx = items.index("Água 5 L")
novo_valor = utilidade[agua_idx] * 1.2
res5 = solve_knapsack(objective="utility", valor_agua=novo_valor)
print(res5)

print("\n=== Sensibilidade: barraca obrigatória ===")
res6 = solve_knapsack(objective="count", fix_barraca=1)
print(res6)