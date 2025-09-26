import pyautogui, pygame, time, random
pygame.init()   
w, h = pyautogui.size()
screen = pygame.display.set_mode((w, h))
pygame.display.set_caption("Happy Halloween!")
coordinates = [(100, 100), (300, 300), (500, 500), (700, 700)]
# xy = random.choice(coordinates)
screen.fill("orange")
img1 = pygame.image.load("pumpkin.png")
img1 = pygame.transform.scale(pygame.transform.rotate(img1, -20), (random.choice(coordinates)))
img2 = pygame.image.load("ghost.png")
img2 = pygame.transform.scale(pygame.transform.rotate(img2, 20), (random.choice(coordinates)))
    
font = pygame.font.SysFont("rockwell", 200)   
text = font.render("Happy Halloween!", True, (0, 0, 0))
a, b = 0, 360
x,y = w//2 - 100, h//2 - 100
while y < h and y > 0:

    y+=1
    screen.fill("orange")
    screen.blit(img1, (x, y))
    # screen.blit(img2, (x,y))
    
    
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_UP:
                y -= 10 
    pygame.display.update()