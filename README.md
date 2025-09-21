# pesquisa-operacional-II
trabalho da Faculdade de Pesquisa Operacional II - Problema da Mochila

# 🎒 Problema da Mochila — Missão em Área Remota

## 📖 Contexto
Este projeto simula a escolha de itens para uma **missão de 2 dias em área remota**, onde a equipe só pode carregar uma **mochila de 40 kg e 70 L de volume**.  
O objetivo é usar técnicas de **Programação Linear Inteira (ILP)** para decidir **quais itens devem ser levados** de forma a maximizar o valor da missão (número de itens ou utilidade total).

---

## 🎯 Objetivos
1. Modelar o problema da mochila com:
   - Limite de **peso** (40 kg).
   - Limite de **volume** (70 L).
   - **Utilidade atribuída** a cada item.
   - Restrições de **dependência** e **incompatibilidade**.

2. Resolver com **ILP (0–1 knapsack problem)** e comparar com a **Relaxação Linear (LP)**.

3. Realizar **análises de sensibilidade** para entender como pequenas mudanças afetam as escolhas finais.

---

## 🛠️ Funcionalidades do Programa
O código Python implementa:

- **Baseline (maximizar número de itens):**  
  Seleção que inclui a maior quantidade de itens possíveis dentro da capacidade.

- **Maximização de utilidade:**  
  Seleção da combinação que gera maior **valor agregado**.

- **Dependências:**  
  - Se a **barraca** for escolhida, é obrigatório levar pelo menos **saco de dormir** ou **jaqueta térmica**.

- **Incompatibilidades:**  
  - Se escolher **câmera**, não pode levar **kit de ferramentas**.

- **Análises de sensibilidade:**  
  - Capacidade reduzida para **36 kg** (–10%).  
  - Capacidade aumentada para **44 kg** (+10%).  
  - Utilidade da **água +20%**.  
  - Barraca obrigatória.

- **Relaxação Linear (LP):**  
  Comparação do resultado fracionário (itens parcialmente incluídos) com o modelo inteiro.

---

## 📊 Resultados Principais

### ✅ Baseline — maximizar nº de itens
- Itens escolhidos: 12  
- Peso: 38 kg  
- Volume: 48 L  
- Objetivo: 12 itens

---

### 🎯 Maximização de utilidade
- Itens escolhidos: 10  
- Peso: 40 kg  
- Volume: 53 L  
- Utilidade total: 370

---

### 📉 Sensibilidade — capacidade 36kg
- Itens escolhidos: 11  
- Peso: 33 kg  
- Volume: 42 L  
- Objetivo: 11 itens

---

### 📈 Sensibilidade — capacidade 44kg
- Itens escolhidos: 13  
- Peso: 43 kg  
- Volume: 53 L  
- Objetivo: 13 itens

---

### 💧 Sensibilidade — água +20% valor utilidade
- Itens escolhidos: 10  
- Peso: 40 kg  
- Volume: 53 L  
- Utilidade total: 370 (inalterado)

---

### 🏕️ Sensibilidade — barraca obrigatória
- Itens escolhidos: 11  
- Peso: 40 kg  
- Volume: 51 L  
- Objetivo: 11 itens

---

## 📂 Estrutura do Projeto
- `mochila_ilp.py` → código Python principal, comentado linha a linha.
- `README.md` → documentação e explicação do projeto.

---

## ⚙️ Como Executar
1. Clone ou baixe o repositório.
2. Instale dependências:
   ```bash
   pip install pulp pandas

