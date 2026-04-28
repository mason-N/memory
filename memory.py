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
def renderlist(can_edit,used_list,length):
    move_on = True
    last_click_pos = (0, 0)
    highlight_position = symbols[0].get_rect().move(530-105*length, 5)
    highlight_number = None
    while move_on:
        screen.fill((250,250,250))
        for event in pygame.event.get():
            if event.type == pygame.QUIT: sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and can_edit: last_click_pos = event.pos
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                move_on = False
        pos = symbols[0].get_rect().move(530-105*length,5)
        linepos = 0
        for symbol in used_list:
            screen.blit(symbols[symbol],pos)
            linepos += 1
            if pos.collidepoint(last_click_pos):
                if highlight_number:
                    swap = used_list[highlight_number]
                    used_list[highlight_number] = used_list[linepos - 1]
                    used_list[linepos - 1] = swap
                    highlight_number = None
                    last_click_pos = (0, 0)
                    highlight_position = None
                else:
                    highlight_position = pos
                    highlight_number = linepos - 1
                    last_click_pos = (0,0)
            if linepos % length == 0:
                pos = pos.move(-210*length, 210)
            pos = pos.move(210,0)
        if highlight_position and can_edit:
            pygame.draw.rect(screen, (250,250,0),highlight_position, 5)
        pygame.display.flip()
for randstr in genrand(20):
    for Str in range(20):
        if randstr == List[Str]:
            randnum.append(Str)
ansernum = []
for randstr in genrand(20):
    for Str in range(20):
        if randstr == List[Str]:
            ansernum.append(Str)
renderlist(False,ansernum,5)
renderlist(True,randnum,5)
if randnum == ansernum:
    while True:
        screen.fill((0,250,0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT: sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN: sys.exit()
        pygame.display.flip()
else:
    while True:
        screen.fill((250,0,0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT: sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN: sys.exit()
        pygame.display.flip()