
import pygame
#import the gaming library pygame

pygame.init()
#initializing all required modules of pygame

screen = pygame.display.set_mode((500, 500))
#set the size-width-and height of the screen

pygame.display.set_caption("my first pygame window")
#set the window title

# load image
image = pygame.image.load("pygame project/my first game screen.png")
image = pygame.transform.scale(image, (200, 200))

# image position (center)
x = 150
y = 150

# display loop
while True:
    # display the window until the x button is pressed
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

    # gray background
    screen.fill((58,58,58))

    # draw image
    screen.blit(image, (x, y))

    pygame.display.update()
    # updating the screen










































