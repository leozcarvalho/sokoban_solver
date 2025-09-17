from time import time
from estruturas import Stack
from grafico.tela import Tela
from time import sleep

def dfs(inicial, print_steps=False):
    pilha = Stack(inicial)
    visitados = set()
    podas=0
    gerados=0
    novos = 0
    start = time()
    atual=inicial
    while not atual.finished():
        atual = pilha.dequeue()
        if print_steps:
            sleep(0.1)
            Tela().print_game(atual.to_str(True))
       
        for child in atual.expand():
            gerados+=1
            if child.finished():
                atual=child

            if child.valid():
                if child not in visitados:
                    pilha.enqueue(child)
            else:
                podas+=1
        visitados.add(atual)

    return atual