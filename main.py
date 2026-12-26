import sys
import pygame
from wall import create_wall

WIDTH, HEIGHT = 1280, 720
TILE_W, TILE_H =  seventy = 70, 100
MAX_TURNS = 18

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Japanese Riichi Mahjong")
font = pygame.font.SysFont(None, 28)
big_font = pygame.font.SysFont(None, 42)
clock = pygame.time.Clock()

wall = create_wall()
hand = sorted([wall.pop() for _ in range(13)], key=lambda t: t.name)
discards = []
turns_remaining = MAX_TURNS
has_drawn = False
selected_index = None
game_over = False
message = "Click DRAW TILE to begin your turn."


def draw_text(text, x, y, color=(240, 240, 240), large=False):
    used_font = big_font if large else font
    screen.blit(used_font.render(text, True, color), (x, y))


def draw_tile(tile, x, y, selected=False):
    rectangle = pygame.Rect(x, y, TILE_W, TILE_H)
    color = (255, 235, 150) if selected else (245, 245, 235)
    pygame.draw.rect(screen, color, rectangle, border_radius=6)
    pygame.draw.rect(screen, (30, 30, 30), rectangle, 2, border_radius=6)

    label = font.render(tile.short_name, True, (20, 20, 20))
    screen.blit(label, label.get_rect(center=rectangle.center))


def draw_button(rectangle, text, enabled=True):
    color = (60, 130, 80) if enabled else (80, 80, 80)
    pygame.draw.rect(screen, color, rectangle, border_radius=6)
    pygame.draw.rect(screen, (220, 220, 220), rectangle, 2, border_radius=6)
    label = font.render(text, True, (255, 255, 255))
    screen.blit(label, label.get_rect(center=rectangle.center))


def start_turn():
    global has_drawn, selected_index, game_over

    if game_over or has_drawn:
        return

    if not wall:
        game_over = True
        return

    hand.append(wall.pop())
    has_drawn = True
    selected_index = None


def discard_tile(index):
    global has_drawn, selected_index, turns_remaining, game_over, message

    if game_over or not has_drawn:
        return

    discards.append(hand.pop(index))
    turns_remaining -= 1
    has_drawn = False
    selected_index = None

    if turns_remaining <= 0:
        game_over = True
        message = "You ran out of turns."
    else:
        message = "Click DRAW TILE for your next turn."


draw_button_rectangle = pygame.Rect(40, 570, 190, 55)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_position = event.pos

            if draw_button_rectangle.collidepoint(mouse_position):
                start_turn()
                continue

            for index in range(len(hand)):
                x = 40 + index * (TILE_W + 8)
                rectangle = pygame.Rect(x, 180, TILE_W, TILE_H)

                if rectangle.collidepoint(mouse_position):
                    if has_drawn:
                        discard_tile(index)
                    break

    screen.fill((25, 100, 75))

    draw_text("Japanese Riichi Mahjong", 40, 30, large=True)
    draw_text(f"Turns remaining: {turns_remaining}", 40, 90)
    draw_text(f"Tiles in wall: {len(wall)}", 300, 90)
    draw_text(message, 40, 135)

    draw_text("Current hand", 40, 155)

    for index, tile in enumerate(hand):
        x = 40 + index * (TILE_W + 8)
        draw_tile(tile, x, 180, index == selected_index)

    draw_text("Discarded tiles", 40, 340)

    for index, tile in enumerate(discards):
        x = 40 + (index % 16) * 72
        y = 375 + (index // 16) * 65
        small_rectangle = pygame.Rect(x, y, 62, 48)
        pygame.draw.rect(screen, (245, 245, 235), small_rectangle)
        pygame.draw.rect(screen, (30, 30, 30), small_rectangle, 2)
        label = font.render(tile.short_name, True, (20, 20, 20))
        screen.blit(label, label.get_rect(center=small_rectangle.center))

    draw_button(draw_button_rectangle, "DRAW TILE", not has_drawn and not game_over)

    if game_over:
        draw_text("GAME OVER", 270, 580, (255, 220, 120), large=True)

    pygame.display.flip()
    clock.tick(60)
