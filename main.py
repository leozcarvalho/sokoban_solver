import argparse
import time
from copy import deepcopy
from threading import Thread
from buscas import bfs, dfs, ucs
from game.position import Position
from grafico.tela import Tela

class State:
    def __init__(self, player, boxes, walls, goals, emp, pai, dir_list=None, cost=1):
        self.player = player
        self.boxes = boxes
        self.walls = walls
        self.goals = goals
        self.emp = emp
        self.cost = cost
        self.dir_list = dir_list if dir_list is not None else []
        self.pai = pai

    def to_str(self, screen=False):
        matrix = []
        for i in range(max(pos.y for pos in self.walls) + 1):
            line = []
            for j in range(max(pos.x for pos in self.walls) + 1):
                pos = Position(j, i)
                if pos == self.player:
                    line.append(" @ ")
                elif pos in self.boxes and pos in self.goals:
                    line.append(" + ")
                elif pos in self.boxes:
                    line.append(" $ ")
                elif pos in self.walls:
                    line.append(" # ")
                elif pos in self.goals:
                    line.append(" * ")
                else:
                    line.append(" . ")
            matrix.append(line)
            if not screen:
                print("".join(line))
        if not screen:
            print("\n")
        return matrix

    def __eq__(self, other):
        return self.boxes.issubset(other.boxes) and self.player == other.player

    def __gt__(self, other):
        return self.cost > other.cost

    def __lt__(self, other):
        return self.cost < other.cost

    def __hash__(self):
        return hash((frozenset(self.boxes), self.player))

    def corner(self, box):
        up_box = box + Position.moves("U") in self.walls
        down_box = box + Position.moves("D") in self.walls
        left_box = box + Position.moves("L") in self.walls
        right_box = box + Position.moves("R") in self.walls
        return (up_box or down_box) and (left_box or right_box)

    def valid(self):
        return all(box in self.goals or not self.corner(box) for box in self.boxes)

    def expand(self):
        moves = []
        for move in ["D", "L", "R", "U"]:
            next_position = Position.moves(move) + self.player
            if next_position in self.walls:
                continue

            if next_position in self.boxes:
                push_pos = next_position + Position.moves(move)
                if push_pos not in self.boxes and push_pos not in self.walls:
                    boxes = self.boxes.copy()
                    boxes.remove(next_position)
                    boxes.add(push_pos)
                    moves.append(
                        State(next_position, boxes, self.walls, self.goals, self.emp, self,
                              self.dir_list + [move], 1)
                    )
            else:
                moves.append(
                    State(next_position, self.boxes, self.walls, self.goals, self.emp, self,
                          self.dir_list + [move], 2)
                )
        return moves

    def finished(self):
        return self.boxes.issubset(self.goals)


def solutions(fases, method):
    algoritmos = {"bfs": bfs, "dfs": dfs, "ucs": ucs}

    if method not in algoritmos:
        print(f"Algoritmo '{method}' não suportado.")
        return

    algoritmo = algoritmos[method]

    for fase in fases:
        print(f"\n--- FASE {fase} ({method.upper()}) ---")
        with open(f"fases/fase{fase}.txt", "r") as f:
            tabuleiro = f.read().split()

        inicial = State(None, set(), set(), set(), set(), None)

        x = y = 0
        for line in tabuleiro:
            for c in line:
                pos = Position(x, y)
                if c == "@":
                    inicial.player = pos
                elif c == "$":
                    inicial.boxes.add(pos)
                elif c == "#":
                    inicial.walls.add(pos)
                elif c == "*":
                    inicial.goals.add(pos)
                elif c == "?":
                    inicial.player = pos
                    inicial.goals.add(pos)
                elif c == "+":
                    inicial.boxes.add(pos)
                    inicial.goals.add(pos)
                else:
                    inicial.emp.add(pos)
                x += 1
            y += 1
            x = 0

        start = time.perf_counter()
        solucao = algoritmo(deepcopy(inicial))
        end = time.perf_counter()
        print(f"Tempo de execução: {end - start:.4f} segundos")
        screen = Tela()
        screen.print_solution(solucao, reverse=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Resolver fases com algoritmos de busca")
    parser.add_argument("algoritmo", choices=["bfs", "dfs", "ucs"], help="Algoritmo de busca a ser utilizado")
    parser.add_argument(
        "--fases",
        nargs="*",
        type=int,
        default=[n for n in range(1, 10)],
        help="Lista de fases para resolver",
    )

    args = parser.parse_args()

    t = Thread(target=solutions, args=(args.fases, args.algoritmo))
    t.start()
    t.join()
