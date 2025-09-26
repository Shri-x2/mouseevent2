import pygame, random, time
pygame.init()
screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption("Oops!")

class Rectangle:
    def __init__(self, x, y, l, h, c):
        self.x, self.y, self.l, self.h, self.c = x, y, l, h, c
        

    def draw(self):
        pygame.draw.rect(screen, self.c, (self.x, self.y, self.l, self.h))
        # self.x = self.x - self.l//2
        # self.y = self.y - self.h//2
        # pygame.Rect.move(self.x, self.y)
    
    def grow(self, dr):
        self.l += dr
        self.h += dr
        pygame.draw.rect(screen, self.c, (self.x, self.y, self.l, self.h))
        # pygame.Rect.move(self.x, self.y)

colours = ["red", "green", "blue", "yellow", "orange", "purple", "cyan"]
clr = [(random.randint(0,255), random.randint(0,255), random.randint(0,255))]
rect = []
length = 10
height = 10
num = 1
x= 395
y= 395
col = (random.choice(clr))
while 1:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
        if e.type == pygame.MOUSEBUTTONDOWN:
            length += 10
            height += 5
            x = x - length//2
            y = y - height//2
            r = Rectangle(x, y, length, height, (random.choice(colours)))
            rect.append(r)
            for i in rect:
                i.draw()
        if e.type == pygame.MOUSEBUTTONUP:
            for i in rect:
                i.grow(30)
        if e.type == pygame.MOUSEMOTION and pygame.mouse.get_pressed()[0]:
            object = Rectangle(e.pos[0], e.pos[1], 10, 10, (random.choice(clr)))
            object.draw()
        if e.type == pygame.MOUSEWHEEL:
            num += 1
    pygame.display.update()