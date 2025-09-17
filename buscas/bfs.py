from time import time
from estruturas import Queue
from grafico.tela import Tela
from time import sleep

def bfs(inicial, print_steps=False):
    start = time()
    gerados=0
    fila = Queue()
    podas = 0
    fila.enqueue(inicial)
    visitados = set()
    atual=inicial
    while not atual.finished():
        atual = fila.dequeue()
        if print_steps:
            sleep(0.25)
            Tela().print_game(atual.to_str(True))
        
        for child in atual.expand():
            gerados+=1
            if child.finished():
                atual=child

            if child.valid():
                if child not in visitados:
                    fila.enqueue(child)
            else:
                podas+=1
        visitados.add(atual)
    return atual