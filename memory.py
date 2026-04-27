import random,pygame,sys
pygame.init()
List = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*(),./;'[]-"
SIZE = 210
def genrand(n):
    mem = ""
    for i in range(1,n+1):
        shift = random.randint(1, i)
        mem = f"{mem}{List[i-1]}"
        for j in range(shift):
            mem = f"{mem[i-1]}{mem[0:i-1]}"
    return mem
symbols = []
for s in range(80):
    if s < 10:
        symbols.append(pygame.image.load(f"tile_0{s}.png"))
    else:
        symbols.append(pygame.image.load(f"tile_{s}.png"))
screen = pygame.display.set_mode((SIZE * 5 + 5,SIZE * 4 + 5))
randnum = []
for randstr in genrand(20):
    for Str in range(20):
        if randstr == List[Str]:
            randnum.append(Str)
lastClickPos = (0,0)
HighlightPosition = symbols[0].get_rect().move(5,5)
while True:
    screen.fill((250,250,250))
    pos = symbols[0].get_rect().move(5,5)
    for event in pygame.event.get():
        if event.type == pygame.QUIT: sys.exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            lastClickPos = event.pos
    linepos = 0
    for symbol in randnum:
        screen.blit(symbols[symbol],pos)
        linepos += 1
        if pos.collidepoint(lastClickPos):
            HighlightPosition = pos
        if linepos % 5 == 0:
            pos = pos.move(-1050, 210)
        pos = pos.move(210,0)
    pygame.draw.rect(screen, (250,250,0),HighlightPosition, 5)
    pygame.display.flip()
