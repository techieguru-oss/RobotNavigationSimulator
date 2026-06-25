import pygame
import time
from queue import PriorityQueue


class AStarSolver:
    """
    A* Pathfinding Solver
    """

    def __init__(self, grid):

        self.grid = grid

        self.nodes_explored = 0
        self.path_length = 0
        self.execution_time = 0

    # ---------------------------------------------------
    # Manhattan Distance
    # ---------------------------------------------------

    @staticmethod
    def heuristic(cell1, cell2):

        return abs(cell1.row - cell2.row) + abs(cell1.col - cell2.col)

    # ---------------------------------------------------
    # Reconstruct Shortest Path
    # ---------------------------------------------------

    def reconstruct_path(self, came_from, current, draw):

        length = 0

        while current in came_from:

            current = came_from[current]

            if not current.is_start():
                current.make_path()

            length += 1

            draw()

        self.path_length = length

    # ---------------------------------------------------
    # Find Path
    # ---------------------------------------------------

    def find_path(self, start, end, draw):

        # Reset statistics
        self.nodes_explored = 0
        self.path_length = 0
        self.execution_time = 0

        start_time = time.perf_counter()

        count = 0

        open_set = PriorityQueue()

        open_set.put((0, count, start))

        came_from = {}

        g_score = {}
        f_score = {}

        for row in self.grid:
            for cell in row:
                g_score[cell] = float("inf")
                f_score[cell] = float("inf")

        g_score[start] = 0

        f_score[start] = self.heuristic(start, end)

        open_hash = {start}

        while not open_set.empty():

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    pygame.quit()
                    return False

            current = open_set.get()[2]

            open_hash.remove(current)

            self.nodes_explored += 1

            if current == end:

                self.reconstruct_path(
                    came_from,
                    end,
                    draw
                )

                end.make_end()

                self.execution_time = (
                    time.perf_counter() - start_time
                )

                return True

            for neighbor in current.neighbors:

                temp_g = g_score[current] + 1

                if temp_g < g_score[neighbor]:

                    came_from[neighbor] = current

                    g_score[neighbor] = temp_g

                    f_score[neighbor] = (
                        temp_g +
                        self.heuristic(neighbor, end)
                    )

                    if neighbor not in open_hash:

                        count += 1

                        open_set.put(
                            (
                                f_score[neighbor],
                                count,
                                neighbor
                            )
                        )

                        open_hash.add(neighbor)

                        if (
                            not neighbor.is_start()
                            and
                            not neighbor.is_end()
                        ):
                            neighbor.make_open()

            draw()
            pygame.time.delay(20)

            if current != start:
                current.make_closed()

        self.execution_time = (
            time.perf_counter() - start_time
        )

        return False

    # ---------------------------------------------------
    # Statistics
    # ---------------------------------------------------

    def print_statistics(self):

        print("\n========== A* Statistics ==========")

        print(f"Nodes Explored : {self.nodes_explored}")

        print(f"Path Length    : {self.path_length}")

        print(
            f"Execution Time : {self.execution_time:.6f} sec"
        )

        print("===================================\n")