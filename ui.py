import pygame
from constants import *

pygame.font.init()

# ==========================================================
# Fonts
# ==========================================================

TITLE_FONT = pygame.font.SysFont("Segoe UI", 32, bold=True)
SUBTITLE_FONT = pygame.font.SysFont("Segoe UI", 20)
HEADING_FONT = pygame.font.SysFont("Segoe UI", 22, bold=True)
TEXT_FONT = pygame.font.SysFont("Segoe UI", 18)
SMALL_FONT = pygame.font.SysFont("Segoe UI", 15)
STATUS_FONT = pygame.font.SysFont("Segoe UI", 18, bold=True)

# ==========================================================
# Theme Colors
# ==========================================================

CARD_BG = (28, 36, 52)
CARD_BORDER = (65, 76, 98)

TITLE_COLOR = (124, 252, 0)
SECTION_COLOR = (0, 170, 255)

TEXT_COLOR = (235, 235, 235)
TEXT_DIM = (185, 185, 185)

STATUS_GREEN = (80, 255, 120)

# ==========================================================
# Helper Functions
# ==========================================================

def draw_text(surface, text, font, color, x, y):
    text_surface = font.render(text, True, color)
    surface.blit(text_surface, (x, y))


def draw_card(surface, x, y, width, height):

    pygame.draw.rect(
        surface,
        CARD_BG,
        (x, y, width, height),
        border_radius=12
    )

    pygame.draw.rect(
        surface,
        CARD_BORDER,
        (x, y, width, height),
        2,
        border_radius=12
    )


# ==========================================================
# Dashboard Background
# ==========================================================

def draw_panel(surface):

    pygame.draw.rect(
        surface,
        PANEL_BG,
        (GRID_WIDTH, 0, PANEL_WIDTH, HEIGHT)
    )


# ==========================================================
# Header
# ==========================================================

def draw_header(surface):

    x = GRID_WIDTH + 22

    draw_text(
        surface,
        "SMART ROBOT",
        TITLE_FONT,
        TITLE_COLOR,
        x,
        10
    )

    draw_text(
        surface,
        "Navigation Simulator",
        SUBTITLE_FONT,
        TEXT_DIM,
        x,
        50
    )

    pygame.draw.line(
        surface,
        CARD_BORDER,
        (GRID_WIDTH + 18, 90),
        (WIDTH - 18, 90),
        2
    )

# ==========================================================
# Quick Start Card
# ==========================================================

def draw_quick_start(surface):

    x = GRID_WIDTH + 15
    y = 100
    width = PANEL_WIDTH - 30
    height = 230

    draw_card(surface, x, y, width, height)

    draw_text(
        surface,
        "🚀 QUICK START",
        HEADING_FONT,
        SECTION_COLOR,
        x + 18,
        y + 15
    )

    instructions = [
        "S  → Place START",
        "E  → Place GOAL",
        "O  → Draw Obstacles",
        "Right Click → Remove Cell",
        "SPACE → Run A*",
        "R  → Reset Grid"
    ]

    yy = y + 55

    for line in instructions:

        draw_text(
            surface,
            line,
            TEXT_FONT,
            TEXT_COLOR,
            x + 18,
            yy
        )

        yy += 28
# ==========================================================
# Legend Card
# ==========================================================

def draw_legend(surface):

    x = GRID_WIDTH + 15
    y = 340

    width = PANEL_WIDTH - 30
    height = 190

    draw_card(surface, x, y, width, height)

    draw_text(
        surface,
        "🎨 LEGEND",
        HEADING_FONT,
        SECTION_COLOR,
        x + 18,
        y + 8
    )

    legend_items = [

        ("Start Node", GREEN),
        ("Goal Node", BLUE),
        ("Obstacle", BLACK),
        ("Open Node", YELLOW),
        ("Closed Node", ORANGE),
        ("Final Path", PURPLE)

    ]

    yy = y + 42

    for label, color in legend_items:

        pygame.draw.rect(
            surface,
            color,
            (x + 20, yy + 2, 18, 18)
        )

        pygame.draw.rect(
            surface,
            (255, 255, 255),
            (x + 20, yy + 2, 18, 18),
            1
        )

        draw_text(
            surface,
            label,
            TEXT_FONT,
            TEXT_COLOR,
            x + 50,
            yy
        )

        yy += 22
# ==========================================================
# Statistics Card
# ==========================================================

def draw_statistics(
    surface,
    nodes=0,
    path_length=0,
    execution_time=0.0
):

    x = GRID_WIDTH + 15
    y = 540

    width = PANEL_WIDTH - 30
    height = 115

    draw_card(surface, x, y, width, height)

    draw_text(
        surface,
        "📊 STATISTICS",
        HEADING_FONT,
        SECTION_COLOR,
        x + 18,
        y + 8
    )

    draw_text(
        surface,
        f"Nodes Explored : {nodes}",
        TEXT_FONT,
        TEXT_COLOR,
        x + 20,
        y + 38
    )

    draw_text(
        surface,
        f"Path Length    : {path_length}",
        TEXT_FONT,
        TEXT_COLOR,
        x + 20,
        y + 62
    )

    draw_text(
        surface,
        f"Time           : {execution_time:.4f} s",
        TEXT_FONT,
        TEXT_COLOR,
        x + 20,
        y + 86
    )

# ==========================================================
# Status Card
# ==========================================================

def draw_status(surface, status="Ready"):

    x = GRID_WIDTH + 15
    y = 658

    width = PANEL_WIDTH - 30
    height = 38

    draw_card(surface, x, y, width, height)

    draw_text(
        surface,
        "Status:",
        HEADING_FONT,
        SECTION_COLOR,
        x + 15,
        y + 6
    )

    draw_text(
        surface,
        status,
        STATUS_FONT,
        WARNING_YELLOW,
        x + 90,
        y + 10
    )


# ==========================================================
# Dashboard
# ==========================================================

def draw_dashboard(
    surface,
    nodes=0,
    path_length=0,
    execution_time=0.0,
    status="Ready"
):

    draw_panel(surface)

    draw_header(surface)

    draw_quick_start(surface)

    draw_legend(surface)

    draw_statistics(
        surface,
        nodes,
        path_length,
        execution_time
    )

    draw_status(
        surface,
        status
    )