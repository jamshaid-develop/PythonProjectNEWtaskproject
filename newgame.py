import pygame
import random
import sys

# ─── Init ─────────────────────────────────────────────────────────────────────
pygame.init()
pygame.display.set_caption("Snake Game")

# ─── Constants ────────────────────────────────────────────────────────────────
CELL   = 30
COLS   = 20
ROWS   = 20
WIDTH  = COLS * CELL
HEIGHT = ROWS * CELL + 80
FPS    = 10

# ─── Colors ───────────────────────────────────────────────────────────────────
BG          = (15,  17,  23)
GRID_COLOR  = (26,  29,  46)
BORDER      = (79, 195, 247)
HEAD_COLOR  = (79, 195, 247)
BODY_COLOR  = (25, 118, 210)
FOOD_COLOR  = (239, 83,  80)
FOOD_SHINE  = (255, 255, 255)
SCORE_BG    = (30,  34,  53)
TEXT_WHITE  = (255, 255, 255)
TEXT_ACCENT = (79,  195, 247)
TEXT_GREY   = (139, 146, 165)
TEXT_GOLD   = (255, 167,  38)
TEXT_GREEN  = (102, 187, 106)
RED         = (239, 83,  80)
PAUSE_COLOR = (255, 167,  38)

# ─── Screen ───────────────────────────────────────────────────────────────────
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock  = pygame.time.Clock()

# ─── Fonts ────────────────────────────────────────────────────────────────────
try:
    font_big   = pygame.font.SysFont("Segoe UI", 42, bold=True)
    font_med   = pygame.font.SysFont("Segoe UI", 26, bold=True)
    font_small = pygame.font.SysFont("Segoe UI", 18)
    font_tiny  = pygame.font.SysFont("Segoe UI", 14)
except:
    font_big   = pygame.font.Font(None, 52)
    font_med   = pygame.font.Font(None, 32)
    font_small = pygame.font.Font(None, 24)
    font_tiny  = pygame.font.Font(None, 18)


# ─── Game Functions ───────────────────────────────────────────────────────────
def new_game():
    mid   = (COLS // 2, ROWS // 2)
    snake = [mid, (mid[0]-1, mid[1]), (mid[0]-2, mid[1])]
    return snake, (1, 0), spawn_food(snake), 0, False, False

def spawn_food(snake):
    while True:
        pos = (random.randint(0, COLS-1), random.randint(0, ROWS-1))
        if pos not in snake:
            return pos

def draw_grid():
    for x in range(0, WIDTH, CELL):
        pygame.draw.line(screen, GRID_COLOR, (x, 80), (x, HEIGHT), 1)
    for y in range(80, HEIGHT, CELL):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y), 1)

def draw_snake(snake):
    for i, (x, y) in enumerate(snake):
        px    = x * CELL
        py    = y * CELL + 80
        color = HEAD_COLOR if i == 0 else BODY_COLOR
        rect  = pygame.Rect(px+3, py+3, CELL-6, CELL-6)
        pygame.draw.rect(screen, color, rect, border_radius=8 if i == 0 else 5)
        if i == 0:
            ey = py + CELL // 3
            pygame.draw.circle(screen, TEXT_WHITE, (px + CELL//3,   ey), 4)
            pygame.draw.circle(screen, TEXT_WHITE, (px + 2*CELL//3, ey), 4)
            pygame.draw.circle(screen, (0,0,0),    (px + CELL//3,   ey), 2)
            pygame.draw.circle(screen, (0,0,0),    (px + 2*CELL//3, ey), 2)

def draw_food(food):
    fx = food[0] * CELL + CELL // 2
    fy = food[1] * CELL + 80 + CELL // 2
    pygame.draw.circle(screen, FOOD_COLOR, (fx, fy), CELL//2 - 4)
    pygame.draw.circle(screen, FOOD_SHINE, (fx+4, fy-4), 3)

def draw_scoreboard(score, high, length):
    pygame.draw.rect(screen, SCORE_BG, (0, 0, WIDTH, 78))
    pygame.draw.line(screen, BORDER, (0, 78), (WIDTH, 78), 2)
    screen.blit(font_med.render("Snake Game", True, TEXT_ACCENT), (12, 22))
    screen.blit(font_tiny.render("SCORE",  True, TEXT_GREY),  (WIDTH//2 - 55, 8))
    screen.blit(font_med.render(str(score), True, TEXT_WHITE),(WIDTH//2 - 45, 26))
    screen.blit(font_tiny.render("BEST",   True, TEXT_GREY),  (WIDTH//2 + 45, 8))
    screen.blit(font_med.render(str(high),  True, TEXT_GOLD), (WIDTH//2 + 48, 26))
    screen.blit(font_tiny.render("LENGTH", True, TEXT_GREY),  (WIDTH-105, 8))
    screen.blit(font_med.render(str(length),True, TEXT_GREEN),(WIDTH-90,  26))

def draw_overlay(line1, line2, col=RED):
    surf = pygame.Surface((WIDTH, HEIGHT-80), pygame.SRCALPHA)
    surf.fill((15, 17, 23, 210))
    screen.blit(surf, (0, 80))
    screen.blit(font_big.render(line1,  True, col).get_rect and
                font_big.render(line1,  True, col),
                font_big.render(line1,  True, col).get_rect(center=(WIDTH//2, HEIGHT//2-20)))
    screen.blit(font_small.render(line2, True, TEXT_WHITE),
                font_small.render(line2, True, TEXT_WHITE).get_rect(center=(WIDTH//2, HEIGHT//2+30)))
    hint = font_tiny.render("R = Restart   |   ESC = Quit", True, TEXT_GREY)
    screen.blit(hint, hint.get_rect(center=(WIDTH//2, HEIGHT//2+65)))

def draw_start():
    screen.fill(BG)
    lines = [
        (font_big,   "Snake Game",                   TEXT_ACCENT,  -90),
        (font_med,   "Press ENTER to Start",         TEXT_WHITE,    0),
        (font_small, "Arrow Keys / WASD  to Move",   TEXT_GREY,    55),
        (font_small, "P = Pause    R = Restart    ESC = Quit", TEXT_GREY, 90),
    ]
    for fnt, text, color, dy in lines:
        surf = fnt.render(text, True, color)
        screen.blit(surf, surf.get_rect(center=(WIDTH//2, HEIGHT//2+dy)))
    pygame.display.flip()


# ─── Main ─────────────────────────────────────────────────────────────────────
def main():
    snake, direction, food, score, game_over, paused = new_game()
    next_dir = direction
    high     = 0

    # Start screen
    draw_start()
    while True:
        ev = pygame.event.wait()
        if ev.type == pygame.QUIT:        pygame.quit(); sys.exit()
        if ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_RETURN: break
            if ev.key == pygame.K_ESCAPE: pygame.quit(); sys.exit()

    # Game loop
    while True:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()
                if event.key == pygame.K_r:
                    snake, direction, food, score, game_over, paused = new_game()
                    next_dir = direction
                if event.key == pygame.K_p and not game_over:
                    paused = not paused
                if not game_over and not paused:
                    if event.key in (pygame.K_UP,    pygame.K_w) and direction != (0, 1):
                        next_dir = (0, -1)
                    if event.key in (pygame.K_DOWN,  pygame.K_s) and direction != (0, -1):
                        next_dir = (0, 1)
                    if event.key in (pygame.K_LEFT,  pygame.K_a) and direction != (1, 0):
                        next_dir = (-1, 0)
                    if event.key in (pygame.K_RIGHT, pygame.K_d) and direction != (-1, 0):
                        next_dir = (1, 0)

        # Move
        if not game_over and not paused:
            direction    = next_dir
            dx, dy       = direction
            hx, hy       = snake[0]
            new_head     = (hx+dx, hy+dy)

            if not (0 <= new_head[0] < COLS and 0 <= new_head[1] < ROWS):
                game_over = True
                if score > high: high = score
            elif new_head in snake[:-1]:
                game_over = True
                if score > high: high = score
            else:
                snake.insert(0, new_head)
                if new_head == food:
                    score += 10
                    food   = spawn_food(snake)
                else:
                    snake.pop()

        # Draw
        screen.fill(BG)
        draw_grid()
        draw_snake(snake)
        draw_food(food)
        pygame.draw.rect(screen, BORDER, (0, 80, WIDTH, HEIGHT-80), 2)
        draw_scoreboard(score, high, len(snake))

        if game_over:
            draw_overlay("GAME OVER", f"Score: {score}   Best: {high}")
        elif paused:
            draw_overlay("PAUSED", "Press P to Resume", PAUSE_COLOR)

        pygame.display.flip()


if __name__ == "__main__":
    main()