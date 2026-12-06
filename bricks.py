import pygame

from settings import (
    GOLD,
    PURPLE,
    BRICK_COLORS,
    brick_rows,
    brick_columns,
    brick_width,
    brick_height,
    brick_spacing
)


def create_bricks():
    """Luo pelin tiilet ja niiden ominaisuudet."""

    new_bricks = []

    for row in range(brick_rows):
        for column in range(brick_columns):

            x = 35 + column * (brick_width + brick_spacing)
            y = 50 + row * (brick_height + brick_spacing)

            brick = pygame.Rect(
                x,
                y,
                brick_width,
                brick_height
            )

            # Kultaiset tiilet
            if row == 0 and column % 3 == 0:
                color = GOLD
                brick_type = "gold"
                hits = 1

            # Vahvat(violetit) tiilet
            elif row == 1 and column % 2 == 0:
                color = PURPLE
                brick_type = "strong"
                hits = 2

            # Tavalliset tiilet
            else:
                color = BRICK_COLORS[row]
                brick_type = "normal"
                hits = 1

            new_bricks.append(
                [brick, color, brick_type, hits]
            )

    return new_bricks
