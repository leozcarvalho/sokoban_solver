# Sokoban Solver

Este projeto implementa um resolvedor de fases do jogo **Sokoban**, utilizando algoritmos de busca clássicos (BFS, DFS e UCS).  

As fases estão localizadas na pasta `fases/`, e o programa permite escolher o algoritmo de busca e as fases a serem resolvidas.

---

## 🚀 Requisitos

- Python 3.10+
- Ambiente virtual (recomendado)
- [pygame](https://www.pygame.org/) (para visualização, se implementado)

---

## ⚙️ Instalação

Clone o repositório e entre na pasta:

```bash
git clone https://github.com/seuusuario/sokoban-solver.git
cd sokoban-solver
```

Crie o ambiente virtual
```bash
python3 -m venv .venv
```

Ative o ambiente virtual:
```bash
source .venv/bin/activate
```

Instale as dependências:
```bash
pip install pygame
```

---

## 🕹️ Como executar

Para rodar o resolvedor, utilize o comando abaixo, escolhendo o algoritmo desejado (`bfs`, `dfs` ou `ucs`):

```bash
python main.py bfs --fases 1 2 3
```

Se não informar as fases, o padrão é resolver as fases de 1 a 30:

```bash
python main.py ucs
```

---

## 📦 Estrutura do Projeto

- `main.py`: Ponto de entrada do programa.
- `buscas/`: Algoritmos de busca (BFS, DFS, UCS).
- `estruturas/`: Estruturas de dados utilizadas.
- `game/`: Lógica de posições e movimentos.
- `grafico/`: Visualização gráfica com pygame.
- `fases/`: Arquivos de fases do Sokoban.

---

## 🔍 Algoritmos implementados

- **BFS (Busca em Largura)**: Explora os estados nível por nível, garantindo o menor número de passos até a solução em grafos não ponderados.  
- **DFS (Busca em Profundidade)**: Explora cada caminho até atingir um estado final ou sem saída, retrocedendo (backtracking) quando necessário.  
- **UCS (Busca de Custo Uniforme)**: Expande sempre o estado com o **menor custo acumulado**, sendo adequado para grafos com pesos positivos.  

---

## 🖼️ Visualização

Se o pygame estiver instalado, o programa mostra a solução animada na tela.

---

## 📄 Licença

Este projeto está sob a licença MIT.

## 🙏 Créditos

Algumas ideias e exemplos de fases foram inspirados pelo desafio Sokoban disponível em [CodinGame](https://www.codingame.com/training/hard/sokoban).