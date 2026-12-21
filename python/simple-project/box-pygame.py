import pygame
import sys

# 1. Initialize Pygame o t-setup dial l-ktiba (Fonts)
pygame.init()
pygame.font.init()  # Had l-ster darouri bach n-affichio l-ktiba

# Setup display
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Game Over Example")

# L-alwan
WHITE = (255, 255, 255)
BLUE = (0, 128, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Setup dial l-ktiba (Font) - nsta3mlo l-font dial system default
font_game_over = pygame.font.SysFont("sans serif", 60)

# Ball properties
ball_x, ball_y = WIDTH // 2, HEIGHT // 2
ball_radius = 15
ball_speed_x, ball_speed_y = 10, 10

# Object dial player (Khasra li ghat-hrek b souris)
# create Rect (x, y, width, height)
player_width = 100
player_height = 40
player_rect = pygame.Rect(0, 0, player_width, player_height)

# Variables dial l-lo3ba
game_active = True  # Toul ma hada True, l-lo3ba khdama. Ila rje3 False = Game Over
clock = pygame.time.Clock()

# --- THE GAME LOOP ---
while True:
    # 2. Handle Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if game_active:
        # 3. Update Game State (Ila kant l-lo3ba khdama)
        
        # A) Nharko l-player b souris (ghadi nakhdo ghir l-X dyal souris, o Y nkhaliwh fixed f l-taht)
        mouse_x, mouse_y = pygame.mouse.get_pos()
        player_rect.centerx = mouse_x  # l-object kay-tb3 souris f l-oasst dialo
        player_rect.bottom = HEIGHT  # Y dima f l-taht dial l-ecran


        # B) Nharko l-kora
        ball_x += ball_speed_x
        ball_y += ball_speed_y

        # C) Bounce off walls
        
        if ball_x - ball_radius < 0 or ball_x + ball_radius > WIDTH:
            ball_speed_x = -ball_speed_x
            BLUE = (0, 0, 0)
            RED=(0,250,0)
        if ball_y - ball_radius < 0 or ball_y + ball_radius > HEIGHT:
            ball_speed_y = -ball_speed_y
            BLUE = (0, 250, 0)
            RED=(0,0,0)
            
        # D) L-Kora qasat Player? (Collision Detection)
        # colliderect() kat-chof ila wahed l-mora7abaq/da2ira qasat l-rect
        # Ghadi n-creaw wahed l-rect khfif hda l-kora ghir bach n-testiw biha
        ball_rect = pygame.Rect(ball_x - ball_radius, ball_y - ball_radius, ball_radius * 2, ball_radius * 2)
        
        if player_rect.colliderect(ball_rect):
            game_active = False # GAME OVER! L-lo3ba kat-hbes hna

    # 4. Draw / Render Everything
    screen.fill(WHITE) # nqiw l-ecran

    if game_active:
        # Rsem l-kora (Blue)
        pygame.draw.circle(screen, BLUE, (ball_x, ball_y), ball_radius)
        # Rsem l-player (Red rectangle)
        pygame.draw.rect(screen, RED, player_rect)
    else:
        # Ila game_active == False, n-affichio Game Over text f l-oasst
        text_surface = font_game_over.render("GAME OVER ..", True, (255,0,0))
        # had l-ster kay-hseb oasst dial l-ecran nichan bach tji l-ktiba m9ada
        text_rect = text_surface.get_rect(center=(WIDTH//2, HEIGHT//2))
        screen.blit(text_surface, text_rect)

    # 5. Flip and Tick
    pygame.display.flip()
    clock.tick(60)