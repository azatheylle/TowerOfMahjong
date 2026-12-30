import sys
import pygame
from wall import create_wall

WIDTH, HEIGHT = 1280, 720
TILE_W, TILE_H = 70, 100
MAX_TURNS = 18

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Japanese Riichi Mahjong")
font = pygame.font.SysFont(None, 28)
big_font = pygame.font.SysFont(None, 42)
clock = pygame.time.Clock()

PIN_BLUE = (35, 95, 145)
PIN_RED = (205, 45, 55)
BAMBOO_GREEN = (45, 130, 70)
BAMBOO_DARK = (25, 85, 45)
MAN_RED = (190, 35, 45)
INK = (25, 25, 25)
IVORY = (245, 245, 235)

wall = create_wall()
hand = sorted([wall.pop() for _ in range(13)], key=lambda tile: tile.sort_key())
drawn_tile = None
discards = []
turns_remaining = MAX_TURNS
has_drawn = False
selected_index = None
game_over = False
message = "Click DRAW TILE to begin your turn."


def draw_text(text, x, y, color=(240, 240, 240), large=False):
    used_font = big_font if large else font
    screen.blit(used_font.render(text, True, color), (x, y))


def draw_tile_face(rectangle, selected=False):
    shadow = rectangle.move(3, 4)
    pygame.draw.rect(screen, (10, 55, 42), shadow, border_radius=8)

    color = (255, 229, 145) if selected else IVORY
    pygame.draw.rect(screen, color, rectangle, border_radius=8)
    pygame.draw.rect(screen, (75, 65, 45), rectangle, 2, border_radius=8)

    inner = rectangle.inflate(-10, -10)
    pygame.draw.rect(screen, (255, 255, 248), inner, border_radius=5)
    pygame.draw.rect(screen, (225, 215, 185), inner, 1, border_radius=5)


def draw_circle(center, radius, color, outline=None, outline_width=2):
    pygame.draw.circle(screen, color, center, radius)
    if outline:
        pygame.draw.circle(screen, outline, center, radius, outline_width)


def draw_pin(number, rectangle):
    positions = {
        1: [(0.5, 0.5)],
        2: [(0.5, 0.28), (0.5, 0.72)],
        3: [(0.31, 0.26), (0.5, 0.5), (0.69, 0.74)],
        4: [(0.31, 0.31), (0.69, 0.31), (0.31, 0.69), (0.69, 0.69)],
        5: [(0.31, 0.31), (0.69, 0.31), (0.5, 0.5), (0.31, 0.69), (0.69, 0.69)],
        6: [(0.31, 0.26), (0.69, 0.26), (0.31, 0.5), (0.69, 0.5), (0.31, 0.74), (0.69, 0.74)],
        7: [(0.31, 0.22), (0.5, 0.34), (0.69, 0.22), (0.31, 0.48), (0.69, 0.48), (0.31, 0.74), (0.69, 0.74)],
        8: [(0.31, 0.22), (0.69, 0.22), (0.31, 0.42), (0.69, 0.42), (0.31, 0.58), (0.69, 0.58), (0.31, 0.78), (0.69, 0.78)],
        9: [(0.31, 0.24), (0.5, 0.24), (0.69, 0.24), (0.31, 0.5), (0.5, 0.5), (0.69, 0.5), (0.31, 0.76), (0.5, 0.76), (0.69, 0.76)],
    }[number]

    radius = max(4, round(rectangle.width * (0.105 if number > 1 else 0.19)))
    for index, (px, py) in enumerate(positions):
        center = (round(rectangle.left + rectangle.width * px),
                  round(rectangle.top + rectangle.height * py))
        color = PIN_RED if number == 1 or (number == 5 and index == 2) else PIN_BLUE
        draw_circle(center, radius, color, (25, 55, 75), 1)
        highlight = (center[0] - radius // 3, center[1] - radius // 3)
        draw_circle(highlight, max(1, radius // 4), (255, 255, 255))


def draw_bamboo(number, rectangle):
    positions = {
        1: [(0.5, 0.5)],
        2: [(0.5, 0.28), (0.5, 0.72)],
        3: [(0.31, 0.27), (0.5, 0.5), (0.69, 0.73)],
        4: [(0.31, 0.29), (0.69, 0.29), (0.31, 0.71), (0.69, 0.71)],
        5: [(0.31, 0.29), (0.69, 0.29), (0.5, 0.5), (0.31, 0.71), (0.69, 0.71)],
        6: [(0.31, 0.25), (0.69, 0.25), (0.31, 0.5), (0.69, 0.5), (0.31, 0.75), (0.69, 0.75)],
        7: [(0.31, 0.23), (0.5, 0.35), (0.69, 0.23), (0.31, 0.51), (0.69, 0.51), (0.31, 0.77), (0.69, 0.77)],
        8: [(0.31, 0.22), (0.69, 0.22), (0.31, 0.42), (0.69, 0.42), (0.31, 0.58), (0.69, 0.58), (0.31, 0.78), (0.69, 0.78)],
        9: [(0.31, 0.24), (0.5, 0.24), (0.69, 0.24), (0.31, 0.5), (0.5, 0.5), (0.69, 0.5), (0.31, 0.76), (0.5, 0.76), (0.69, 0.76)],
    }[number]

    rod_width = max(5, round(rectangle.width * 0.105))
    rod_height = max(13, round(rectangle.height * 0.16))
    for px, py in positions:
        center_x = round(rectangle.left + rectangle.width * px)
        center_y = round(rectangle.top + rectangle.height * py)
        rod = pygame.Rect(center_x - rod_width // 2, center_y - rod_height // 2,
                          rod_width, rod_height)
        pygame.draw.rect(screen, BAMBOO_GREEN, rod, border_radius=3)
        pygame.draw.rect(screen, BAMBOO_DARK, rod, 1, border_radius=3)
        pygame.draw.line(screen, (205, 225, 160),
                         (rod.left + 2, rod.top + 2), (rod.left + 2, rod.bottom - 2), 2)
        for segment in (0.34, 0.66):
            y = round(rod.top + rod.height * segment)
            pygame.draw.line(screen, BAMBOO_DARK, (rod.left, y), (rod.right, y), 1)


def draw_man(number, rectangle):
    number_font = pygame.font.SysFont("Microsoft YaHei", max(20, round(rectangle.height * 0.25)),
                                      bold=True)
    character_font = pygame.font.SysFont("Microsoft YaHei", max(18, round(rectangle.height * 0.22)),
                                         bold=True)
    number_text = number_font.render(str(number), True, MAN_RED)
    character_text = character_font.render("\u842c", True, MAN_RED)
    screen.blit(number_text, number_text.get_rect(centerx=rectangle.centerx,
                                                   top=rectangle.top + 10))
    screen.blit(character_text, character_text.get_rect(centerx=rectangle.centerx,
                                                        bottom=rectangle.bottom - 9))


def draw_honor(tile, rectangle):
    label = tile.name
    if label in ("East", "South", "West", "North"):
        color = (45, 90, 155)
        glyph = {"East": "E", "South": "S", "West": "W", "North": "N"}[label]
        glyph_font = pygame.font.SysFont(None, max(34, round(rectangle.height * 0.42)), bold=True)
        text = glyph_font.render(glyph, True, color)
        screen.blit(text, text.get_rect(center=rectangle.center))
        pygame.draw.circle(screen, color, rectangle.center, round(rectangle.width * 0.28), 3)
    elif label == "White":
        color = (45, 95, 145)
        frame = rectangle.inflate(-round(rectangle.width * 0.32), -round(rectangle.height * 0.32))
        pygame.draw.rect(screen, color, frame, 4, border_radius=3)
    elif label == "Green":
        color = (35, 135, 70)
        center = rectangle.center
        pygame.draw.circle(screen, color, center, round(rectangle.width * 0.19))
        pygame.draw.circle(screen, (255, 255, 255), center, round(rectangle.width * 0.08))
    else:
        color = (195, 45, 50)
        pygame.draw.polygon(screen, color, [
            (rectangle.centerx, rectangle.top + 18),
            (rectangle.right - 18, rectangle.centery),
            (rectangle.centerx, rectangle.bottom - 18),
            (rectangle.left + 18, rectangle.centery),
        ])


def draw_tile_art(tile, rectangle):
    if tile.name.endswith(" Man"):
        draw_man(int(tile.name.split()[0]), rectangle)
    elif tile.name.endswith(" Pin"):
        draw_pin(int(tile.name.split()[0]), rectangle)
    elif tile.name.endswith(" Sou"):
        draw_bamboo(int(tile.name.split()[0]), rectangle)
    else:
        draw_honor(tile, rectangle)


def draw_tile_signifier(tile, rectangle):
    signifier_font = pygame.font.SysFont(None, max(11, round(rectangle.height * 0.16)), bold=True)
    label = signifier_font.render(tile.short_name, True, INK)
    label_position = label.get_rect(top=rectangle.top + 4,
                                    right=rectangle.right - 4)
    screen.blit(label, label_position)


def draw_tile(tile, x, y, selected=False):
    rectangle = pygame.Rect(x, y, TILE_W, TILE_H)
    draw_tile_face(rectangle, selected)
    draw_tile_art(tile, rectangle)
    draw_tile_signifier(tile, rectangle)


def draw_button(rectangle, text, enabled=True):
    color = (60, 130, 80) if enabled else (80, 80, 80)
    pygame.draw.rect(screen, color, rectangle, border_radius=6)
    pygame.draw.rect(screen, (220, 220, 220), rectangle, 2, border_radius=6)
    label = font.render(text, True, (255, 255, 255))
    screen.blit(label, label.get_rect(center=rectangle.center))


def start_turn():
    global drawn_tile, has_drawn, selected_index, game_over

    if game_over or has_drawn:
        return

    if not wall:
        game_over = True
        return

    drawn_tile = wall.pop()
    has_drawn = True
    selected_index = None


def discard_tile(index):
    global drawn_tile, has_drawn, selected_index, turns_remaining, game_over, message

    if game_over or not has_drawn:
        return

    if index == len(hand):
        discards.append(drawn_tile)
        drawn_tile = None
    else:
        discards.append(hand.pop(index))
        hand.append(drawn_tile)
        drawn_tile = None
        hand.sort(key=lambda tile: tile.sort_key())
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

            if has_drawn:
                drawn_rectangle = pygame.Rect(
                    40 + len(hand) * (TILE_W + 8) + 24, 180, TILE_W, TILE_H
                )
                if drawn_rectangle.collidepoint(mouse_position):
                    discard_tile(len(hand))

    screen.fill((25, 100, 75))

    draw_text("Japanese Riichi Mahjong", 40, 30, large=True)
    draw_text(f"Turns remaining: {turns_remaining}", 40, 90)
    draw_text(f"Tiles in wall: {len(wall)}", 300, 90)
    draw_text(message, 40, 135)

    draw_text("Current hand", 40, 155)

    for index, tile in enumerate(hand):
        x = 40 + index * (TILE_W + 8)
        draw_tile(tile, x, 180, index == selected_index)

    if drawn_tile is not None:
        drawn_x = 40 + len(hand) * (TILE_W + 8) + 24
        draw_tile(drawn_tile, drawn_x, 180, selected_index == len(hand))

    draw_text("Discarded tiles", 40, 340)

    for index, tile in enumerate(discards):
        x = 40 + (index % 16) * 72
        y = 375 + (index // 16) * 65
        small_rectangle = pygame.Rect(x, y, 62, 48)
        draw_tile_face(small_rectangle)
        art_rectangle = small_rectangle.inflate(-6, -6)
        draw_tile_art(tile, art_rectangle)
        draw_tile_signifier(tile, art_rectangle)

    draw_button(draw_button_rectangle, "DRAW TILE", not has_drawn and not game_over)

    if game_over:
        draw_text("GAME OVER", 270, 580, (255, 220, 120), large=True)

    pygame.display.flip()
    clock.tick(60)
