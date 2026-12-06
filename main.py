
# pylint: disable=no-member

import pygame
import sys
from bricks import create_bricks
from settings import (
    WIDTH, HEIGHT,
    BLACK, WHITE, BLUE, RED, GOLD, PURPLE, LIGHT_PURPLE,
    BRICK_COLORS,
    paddle_width, paddle_height, paddle_speed,
    ball_radius,
    initial_ball_speed, max_ball_speed,
    brick_rows, brick_columns,
    brick_width, brick_height, brick_spacing
)

# Käynnistetään Pygame
pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Breakout - Tiilien rikkomispeli")

# Pelin kellotaajuus
clock = pygame.time.Clock()

# Mailan sijainti
paddle_x = WIDTH // 2 - paddle_width // 2
paddle_y = HEIGHT - 50

# Pallon sijainti ja nopeus
ball_x = WIDTH // 2
ball_y = HEIGHT // 2
ball_speed_x = initial_ball_speed
ball_speed_y = -initial_ball_speed

# Seuraava pistemäärä, jolla pallo nopeutuu
next_speed_score = 100

# Pisteet ja elämät
score = 0
lives = 3

# Fontit
font = pygame.font.Font(None, 36)
large_font = pygame.font.Font(None, 60)

# Pelin tila
game_over = False
game_won = False





bricks = create_bricks()


def reset_game():
    """Palauttaa pelin alkuasetuksiin."""

    global paddle_x
    global ball_x, ball_y
    global ball_speed_x, ball_speed_y
    global score, lives, bricks
    global next_speed_score
    global game_over, game_won

    # Maila keskelle
    paddle_x = WIDTH // 2 - paddle_width // 2

    # Pallo keskelle
    ball_x = WIDTH // 2
    ball_y = HEIGHT // 2

    # Pallon alkuperäinen nopeus
    ball_speed_x = initial_ball_speed
    ball_speed_y = -initial_ball_speed

    # Pisteet ja elämät
    score = 0
    lives = 3

    # Nopeutumisen palautus
    next_speed_score = 100

    # Luodaan tiilet uudelleen
    bricks = create_bricks()

    # Pelin tilan palautus
    game_over = False
    game_won = False


# Pelisilmukka
running = True

while running:

    # Tapahtumien käsittely
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Uuden pelin aloittaminen ENTER-näppäimellä
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_RETURN:

                if game_over or game_won:
                    reset_game()

    # Pelin tapahtumat vain pelin ollessa käynnissä
    if not game_over and not game_won:

        # Näppäimistön ohjaus
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            paddle_x -= paddle_speed

        if keys[pygame.K_RIGHT]:
            paddle_x += paddle_speed

        # Estetään mailan poistuminen ruudulta
        if paddle_x < 0:
            paddle_x = 0

        if paddle_x + paddle_width > WIDTH:
            paddle_x = WIDTH - paddle_width

        # Pallon liikkuminen
        ball_x += ball_speed_x
        ball_y += ball_speed_y

        # Pallon törmäykset sivuseinien kanssa
        if ball_x - ball_radius <= 0:
            ball_x = ball_radius
            ball_speed_x = abs(ball_speed_x)

        if ball_x + ball_radius >= WIDTH:
            ball_x = WIDTH - ball_radius
            ball_speed_x = -abs(ball_speed_x)

        # Pallon törmäys yläreunaan
        if ball_y - ball_radius <= 0:
            ball_y = ball_radius
            ball_speed_y = abs(ball_speed_y)

        # Mailan suorakulmio
        paddle_rect = pygame.Rect(
            paddle_x,
            paddle_y,
            paddle_width,
            paddle_height
        )

        # Pallon suorakulmio
        ball_rect = pygame.Rect(
            ball_x - ball_radius,
            ball_y - ball_radius,
            ball_radius * 2,
            ball_radius * 2
        )

        # Pallon törmäys mailaan
        if ball_rect.colliderect(paddle_rect) and ball_speed_y > 0:

            ball_y = paddle_y - ball_radius
            ball_speed_y = -abs(ball_speed_y)

        # Pallon törmäys tiileihin
        for brick_data in bricks[:]:

            brick, color, brick_type, hits = brick_data

            if ball_rect.colliderect(brick):

                # Vähennetään tiilen kestävyyttä
                brick_data[3] -= 1

                # Vahva tiili vaalenee ensimmäisen osuman jälkeen
                if brick_data[3] == 1 and brick_type == "strong":
                    brick_data[1] = LIGHT_PURPLE

                # Poistetaan tiili, kun kestävyys loppuu
                if brick_data[3] <= 0:

                    bricks.remove(brick_data)

                    # Pisteet tiilityypin mukaan
                    if brick_type == "gold":
                        score += 50

                    elif brick_type == "strong":
                        score += 20

                    else:
                        score += 10

                    # Pallon nopeuttaminen
                    while score >= next_speed_score:

                        current_speed = max(
                            abs(ball_speed_x),
                            abs(ball_speed_y)
                        )

                        if current_speed < max_ball_speed:
                            ball_speed_x *= 1.1
                            ball_speed_y *= 1.1

                            # Varmistetaan nopeuden yläraja
                            if abs(ball_speed_x) > max_ball_speed:
                                ball_speed_x = (
                                    max_ball_speed
                                    if ball_speed_x > 0
                                    else -max_ball_speed
                                )

                            if abs(ball_speed_y) > max_ball_speed:
                                ball_speed_y = (
                                    max_ball_speed
                                    if ball_speed_y > 0
                                    else -max_ball_speed
                                )

                        next_speed_score += 100

                # Pallon suunnan muuttaminen
                ball_speed_y *= -1
                break

        # Tarkistetaan, putoaako pallo pelialueelta
        if ball_y - ball_radius > HEIGHT:

            lives -= 1

            # Palautetaan pallo keskelle
            ball_x = WIDTH // 2
            ball_y = HEIGHT // 2

            # Palautetaan pallon nopeus
            ball_speed_x = initial_ball_speed
            ball_speed_y = -initial_ball_speed

        # Tarkistetaan häviö ja voitto
        if lives <= 0:
            game_over = True

        if len(bricks) == 0:
            game_won = True

    
    # ELEMENTTIEN PIIRTÄMINEN
   

    # Piirretään tausta
    screen.fill(BLACK)

    # Piirretään maila
    pygame.draw.rect(
        screen,
        BLUE,
        (paddle_x, paddle_y, paddle_width, paddle_height)
    )

    # Piirretään pallo
    pygame.draw.circle(
        screen,
        RED,
        (int(ball_x), int(ball_y)),
        ball_radius
    )

  # Piirretään tiilet
    for brick, color, brick_type, hits in bricks:
        pygame.draw.rect(screen, color, brick)

        # Lisätään kultaisen tiilen valkoinen reunus
        if brick_type == "gold":
            pygame.draw.rect(screen, WHITE, brick, 3)

    # Näytetään pisteet
    score_text = font.render(
        f"Pisteet: {score}",
        True,
        WHITE
    )
    screen.blit(score_text, (10, 10))

    # Näytetään elämät
    lives_text = font.render(
        f"Elämät: {lives}",
        True,
        WHITE
    )
    screen.blit(
        lives_text,
        (WIDTH - lives_text.get_width() - 10, 10)
    )

    # Näytetään vaikeustaso
    current_speed = max(
        abs(ball_speed_x),
        abs(ball_speed_y)
    )

    if current_speed < 5:
        difficulty = "Helppo"

    elif current_speed < 7:
        difficulty = "Keskitaso"

    else:
        difficulty = "Vaikea"

    difficulty_text = font.render(
        f"Vaikeustaso: {difficulty}",
        True,
        WHITE
    )
    screen.blit(difficulty_text, (10, 40))

    # Voitto- tai häviöilmoitus
    if game_over or game_won:

        if game_won:
            message = "VOITIT PELIN!"
        else:
            message = "PELI LOPPUI!"

        end_text = large_font.render(
            message,
            True,
            WHITE
        )

        screen.blit(
            end_text,
            (
                WIDTH // 2 - end_text.get_width() // 2,
                HEIGHT // 2 - 40
            )
        )

        restart_text = font.render(
            "Paina ENTER pelataksesi uudelleen",
            True,
            WHITE
        )

        screen.blit(
            restart_text,
            (
                WIDTH // 2 - restart_text.get_width() // 2,
                HEIGHT // 2 + 25
            )
        )

    # Päivitetään näyttö
    pygame.display.flip()

    # FPS
    clock.tick(60)


# Suljetaan Pygame
pygame.quit()
sys.exit()
