from enum import Enum

# =====================================================
# WINDOW SETTINGS
# =====================================================

GRID_WIDTH = 950
PANEL_WIDTH = 380

WIDTH = GRID_WIDTH + PANEL_WIDTH
HEIGHT = 700

ROWS = 25
COLS = 25

CELL_SIZE = GRID_WIDTH // COLS
GRID_HEIGHT = CELL_SIZE * ROWS

FPS = 60

# =====================================================
# COLORS
# =====================================================

WHITE = (245, 245, 245)
BLACK = (25, 25, 25)

GREY = (180, 180, 180)
LIGHT_GREY = (220, 220, 220)

BACKGROUND = (232, 235, 240)

GREEN = (46, 204, 113)
BLUE = (52, 152, 219)

YELLOW = (241, 196, 15)
ORANGE = (230, 126, 34)

PURPLE = (155, 89, 182)

CYAN = (26, 188, 156)

RED = (231, 76, 60)

DARK_BLUE = (18, 28, 45)

PANEL_BG = (18, 28, 45)

PANEL_BORDER = (60, 70, 90)

CARD_BG = (28, 36, 52)

CARD_BORDER = (65, 76, 98)

TITLE_GREEN = (124, 252, 0)

TEXT_WHITE = (245, 245, 245)

TEXT_GREY = (190, 190, 190)

SECTION_BLUE = (0, 170, 255)

SUCCESS_GREEN = (80, 255, 120)

WARNING_YELLOW = (255, 220, 50)

# =====================================================
# FONTS
# =====================================================

TITLE_FONT_SIZE = 30
HEADING_FONT_SIZE = 22
TEXT_FONT_SIZE = 18
SMALL_FONT_SIZE = 16

# =====================================================
# CELL STATES
# =====================================================

class CellState(Enum):

    EMPTY = 0

    OBSTACLE = 1

    START = 2

    END = 3

    OPEN = 4

    CLOSED = 5

    PATH = 6

    ROBOT = 7