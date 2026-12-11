# ==========================================
# SESSION 3 - PYGAME: CATCH THE BALL
# ==========================================

import pygame
import random


# ==========================================
# INITIALIZE PYGAME
# ==========================================

pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")

# Game clock
clock = pygame.time.Clock()


# ==========================================
# COLORS
# ==========================================

BACKGROUND = (20, 20, 35)
PADDLE_COLOR = (0, 200, 255)
BALL_COLOR = (255, 200, 0)
TEXT_COLOR = (255, 255, 255)


# ==========================================
# PADDLE SETTINGS
# ==========================================

paddle = pygame.Rect(350, 550, 100, 20)

paddle_speed = 8


# ==========================================
# BALL SETTINGS
# ==========================================

ball = pygame.Rect(
    random.randint(0, WIDTH - 30),
    0,
    30,
    30
)

ball_speed = 5


# ==========================================
# SCORE SETTINGS
# ==========================================

score = 0
missed = 0

font = pygame.font.SysFont(None, 40)
game_over_font = pygame.font.SysFont(None, 75)


# ==========================================
# MAIN GAME LOOP
# ==========================================

running = True
game_over = False

while running:

    # ======================================
    # 1. EVENTS
    # ======================================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False


    # ======================================
    # 2. UPDATE
    # ======================================

    if not game_over:

        # Keyboard movement
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            paddle.x -= paddle_speed

        if keys[pygame.K_RIGHT]:
            paddle.x += paddle_speed

        # Keep paddle inside the screen
        paddle.clamp_ip(screen.get_rect())


        # Move the ball downward
        ball.y += ball_speed


        # Check collision with paddle
        if paddle.colliderect(ball):

            score += 1

            # Increase difficulty
            ball_speed += 1

            # Reset ball position
            ball.topleft = (
                random.randint(0, WIDTH - 30),
                0
            )


        # Check if ball is missed
        if ball.top > HEIGHT:

            missed += 1

            # Reset ball position
            ball.topleft = (
                random.randint(0, WIDTH - 30),
                0
            )


        # Game over after 3 misses
        if missed >= 3:
            game_over = True


    # ======================================
    # 3. DRAW
    # ======================================

    # Clear screen
    screen.fill(BACKGROUND)


    # Draw paddle
    pygame.draw.rect(
        screen,
        PADDLE_COLOR,
        paddle,
        border_radius=6
    )


    # Draw ball
    if not game_over:
        pygame.draw.ellipse(
            screen,
            BALL_COLOR,
            ball
        )


    # Display score and missed count
    score_text = font.render(
        f"Score: {score}   Missed: {missed}",
        True,
        TEXT_COLOR
    )

    screen.blit(score_text, (10, 10))


    # Game over message
    if game_over:

        game_over_text = game_over_font.render(
            "GAME OVER",
            True,
            (255, 80, 80)
        )

        final_score = font.render(
            f"Final Score: {score}",
            True,
            TEXT_COLOR
        )

        screen.blit(
            game_over_text,
            (WIDTH // 2 - 180, HEIGHT // 2 - 50)
        )

        screen.blit(
            final_score,
            (WIDTH // 2 - 100, HEIGHT // 2 + 30)
        )


    # Update display
    pygame.display.flip()

    # Maintain 60 FPS
    clock.tick(60)


# ==========================================
# QUIT PYGAME
# ==========================================

pygame.quit()
