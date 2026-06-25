import pygame
from constants import *

class Cell:

    def __init__(self, row, col):

        self.row = row
        self.col = col

        self.x = col * CELL_SIZE
        self.y = row * CELL_SIZE

        self.state = CellState.EMPTY

        self.neighbors = []

    # -------------------------
    # State Checking
    # -------------------------

    def is_empty(self):
        return self.state == CellState.EMPTY

    def is_obstacle(self):
        return self.state == CellState.OBSTACLE

    def is_start(self):
        return self.state == CellState.START

    def is_end(self):
        return self.state == CellState.END

    # -------------------------
    # State Changes
    # -------------------------

    def make_obstacle(self):
        self.state = CellState.OBSTACLE

    def make_start(self):
        self.state = CellState.START

    def make_end(self):
        self.state = CellState.END

    def make_open(self):
        self.state = CellState.OPEN

    def make_closed(self):
        self.state = CellState.CLOSED

    def make_path(self):
        self.state = CellState.PATH

    def make_robot(self):
        self.state = CellState.ROBOT

    def reset(self):
        self.state = CellState.EMPTY

    # -------------------------
    # Drawing
    # -------------------------

    def draw(self, win):

        color_map = {
            CellState.EMPTY: WHITE,
            CellState.OBSTACLE: BLACK,
            CellState.START: GREEN,
            CellState.END: BLUE,
            CellState.OPEN: YELLOW,
            CellState.CLOSED: ORANGE,
            CellState.PATH: PURPLE,
            CellState.ROBOT: CYAN,
        }

        pygame.draw.rect(
            win,
            color_map[self.state],
            (self.x, self.y, CELL_SIZE, CELL_SIZE)
        )

        pygame.draw.rect(
            win,
            GREY,
            (self.x, self.y, CELL_SIZE, CELL_SIZE),
            1
        )

    # -------------------------
    # Neighbor Update
    # -------------------------

    def update_neighbors(self, grid):

        self.neighbors = []

        # Down
        if self.row < ROWS - 1:
            neighbor = grid[self.row + 1][self.col]
            if not neighbor.is_obstacle():
                self.neighbors.append(neighbor)

        # Up
        if self.row > 0:
            neighbor = grid[self.row - 1][self.col]
            if not neighbor.is_obstacle():
                self.neighbors.append(neighbor)

        # Right
        if self.col < COLS - 1:
            neighbor = grid[self.row][self.col + 1]
            if not neighbor.is_obstacle():
                self.neighbors.append(neighbor)

        # Left
        if self.col > 0:
            neighbor = grid[self.row][self.col - 1]
            if not neighbor.is_obstacle():
                self.neighbors.append(neighbor)

    def __lt__(self, other):
        return False


# ==========================
# Grid Functions
# ==========================

def create_grid():

    grid = []

    for row in range(ROWS):

        grid.append([])

        for col in range(COLS):

            grid[row].append(Cell(row, col))

    return grid


def draw_grid(win, grid):

    win.fill(BACKGROUND)

    # Grid Area
    pygame.draw.rect(
        win,
        WHITE,
        (0, 0, GRID_WIDTH, GRID_HEIGHT)
    )

    for row in grid:
        for cell in row:
            cell.draw(win)

def get_clicked_position(pos):

    x, y = pos

    if x >= GRID_WIDTH:
        return None

    row = y // CELL_SIZE
    col = x // CELL_SIZE

    return row, col