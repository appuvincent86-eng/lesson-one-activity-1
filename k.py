import pygame
def main():
    pygame.init()
    screen = pygame.display.set_mode((500, 500))
my_colorsdict = {
    "white": (255, 255, 255),
    "green": (0, 255, 0),
    "blue": (0, 0, 255),
    "orange": (255, 165, 0),
    "purple": (128, 0, 128),
}
current_color=my_colorsdict["white"]
x = 50
y = 50
width = 50
height = 50
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                y -= 10
            elif event.key == pygame.K_DOWN:
                y += 10
            elif event.key == pygame.K_LEFT:
                x -= 10
            elif event.key == pygame.K_RIGHT:
                x += 10
    screen.fill((255, 255, 255))
    pygame.draw.rect(screen, current_color, (x, y, width, height))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
