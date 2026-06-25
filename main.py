import pygame
import time

from astar import AStarSolver
from constants import *
from grid import *
from ui import draw_dashboard

pygame.init()

# ==========================================================
# Window Setup
# ==========================================================

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Smart Robot Navigation Simulator")

clock = pygame.time.Clock()

# ==========================================================
# Main Function
# ==========================================================

def main():

    # Create grid
    grid = create_grid()

    # Start & Goal nodes
    start = None
    end = None

    # Current editing mode
    mode = "obstacle"

    # Dashboard variables
    status = "Ready"
    nodes_explored = 0
    path_length = 0
    execution_time = 0.0

    running = True

    while running:

        clock.tick(FPS)

        # --------------------------------------------------
        # Draw Grid
        # --------------------------------------------------

        draw_grid(WIN, grid)

        # --------------------------------------------------
        # Draw Dashboard
        # --------------------------------------------------

        draw_dashboard(
            WIN,
            nodes_explored,
            path_length,
            execution_time,
            status
        )

        pygame.display.update()

        # --------------------------------------------------
        # Event Handling
        # --------------------------------------------------

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            # ==============================================
            # Keyboard Controls
            # ==============================================

            if event.type == pygame.KEYDOWN:

                # ------------------------------------------
                # Place Start Node
                # ------------------------------------------

                if event.key == pygame.K_s:

                    mode = "start"
                    status = "Click to place START"

                # ------------------------------------------
                # Place Goal Node
                # ------------------------------------------

                elif event.key == pygame.K_e:

                    mode = "end"
                    status = "Click to place GOAL"

                # ------------------------------------------
                # Obstacle Mode
                # ------------------------------------------

                elif event.key == pygame.K_o:

                    mode = "obstacle"
                    status = "Obstacle Mode"

                # ------------------------------------------
                # Reset Grid
                # ------------------------------------------

                elif event.key == pygame.K_r:

                    grid = create_grid()

                    start = None
                    end = None

                    nodes_explored = 0
                    path_length = 0
                    execution_time = 0.0

                    status = "Grid Reset"

                # ------------------------------------------
                # Run A*
                # ------------------------------------------

                elif event.key == pygame.K_SPACE:

                    if start and end:

                        status = "Searching..."

                        for row in grid:
                            for cell in row:
                                cell.update_neighbors(grid)

                        solver = AStarSolver(grid)

                        start_time = time.perf_counter()

                        found = solver.find_path(
                            start,
                            end,
                            lambda: draw_grid(WIN, grid)
                        )

                        execution_time = (
                            time.perf_counter() - start_time
                        )

                        # ----------------------------------
                        # Update Statistics
                        # ----------------------------------

                        if hasattr(solver, "nodes_explored"):
                            nodes_explored = solver.nodes_explored

                        if hasattr(solver, "path_length"):
                            path_length = solver.path_length

                        # ----------------------------------
                        # Update Status
                        # ----------------------------------

                        if found:
                            status = "Path Found"
                        else:
                            status = "No Path Found"

            # ==============================================
            # Mouse Controls
            # ==============================================

            if pygame.mouse.get_pressed()[0]:

                pos = pygame.mouse.get_pos()

                clicked = get_clicked_position(pos)

                if clicked is None:
                    continue

                row, col = clicked

                if row >= ROWS or col >= COLS:
                    continue

                cell = grid[row][col]

                # ------------------------------------------
                # Place Obstacle
                # ------------------------------------------

                if mode == "obstacle":

                    if cell != start and cell != end:
                        cell.make_obstacle()

                # ------------------------------------------
                # Place Start
                # ------------------------------------------

                elif mode == "start":

                    if start:
                        start.reset()

                    start = cell
                    start.make_start()

                    status = "Start Placed"

                    mode = "obstacle"

                # ------------------------------------------
                # Place Goal
                # ------------------------------------------

                elif mode == "end":

                    if end:
                        end.reset()

                    end = cell
                    end.make_end()

                    status = "Goal Placed"

                    mode = "obstacle"

            # ==============================================
            # Right Click → Reset Cell
            # ==============================================

            if pygame.mouse.get_pressed()[2]:

                pos = pygame.mouse.get_pos()

                clicked = get_clicked_position(pos)

                if clicked is None:
                    continue

                row, col = clicked

                if row >= ROWS or col >= COLS:
                    continue

                cell = grid[row][col]

                if cell == start:
                    start = None

                if cell == end:
                    end = None

                cell.reset()

    pygame.quit()


if __name__ == "__main__":
    main()