from time import time
from estruturas import PriorityQueue
from grafico.tela import Tela
from time import sleep

def ucs(inicial, print_steps=False):
    start = time()
    fila = PriorityQueue()
    podas = 0
    gerados = 0
    fila.enqueue_with_priority(inicial, inicial.cost)
    visitados = set()
    atual=inicial
    while not atual.finished():
        atual = fila.dequeue()[0]
        if print_steps:
            sleep(0.1)
            Tela().print_game(atual.to_str(True))

        for child in atual.expand():
            gerados+=1

            if child.finished():
                atual=child
            if child.valid():
                if child not in visitados:
                    fila.enqueue_with_priority(child, child.cost)
            else:
                podas+=1
        visitados.add(atual)

    return atual