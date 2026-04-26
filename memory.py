import random,pygame,sys
pygame.init()
List = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*(),./;'[]-"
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
screen = pygame.display.set_mode((1055,845))
randnum = []
for randstr in genrand(20):
    for Str in range(20):
        if randstr == List[Str]:
            randnum.append(Str)
while True:
    screen.fill((0,0,0))
    pos = symbols[0].get_rect().move(5,5)
    for event in pygame.event.get():
        if event.type == pygame.QUIT: sys.exit()
    linepos = 0
    for symbol in randnum:
        screen.blit(symbols[symbol],pos)
        linepos += 1
        if linepos % 5 == 0:
            pos = pos.move(-1050, 210)
        pos = pos.move(210,0)
    pygame.display.flip()
