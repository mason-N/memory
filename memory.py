import random,pygame,sys
import time

pygame.init()
SIZE = 210
def genrand(n):
    mem = []
    for i in range(1,n+1):
        shift = random.randint(1, i)
        mem.append(i)
        for j in range(shift):
            j = mem[i - 1]
            mem[1:] = mem[0:i - 1]
            mem[0] = j
    return mem
symbols = []
for s in range(80):
    if s < 10:
        symbols.append(pygame.image.load(f"tile_0{s}.png"))
    else:
        symbols.append(pygame.image.load(f"tile_{s}.png"))
screen = pygame.display.set_mode((SIZE * 5 + 5,SIZE * 4 + 5))
def renderlist(can_edit,used_list,length,offset,back,HighlightNum):
    move_on = True
    last_click_pos = (0, 0)
    highlight_position = None
    while move_on:
        screen.fill(back)
        for event in pygame.event.get():
            if event.type == pygame.QUIT: sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and can_edit: last_click_pos = event.pos
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                move_on = False
                return 6
            if event.type == pygame.KEYDOWN and event.key == pygame.K_1:
                move_on = False
                return 1
            if event.type == pygame.KEYDOWN and event.key == pygame.K_2:
                move_on = False
                return 2
            if event.type == pygame.KEYDOWN and event.key == pygame.K_3:
                move_on = False
                return 3
            if event.type == pygame.KEYDOWN and event.key == pygame.K_4:
                move_on = False
                return 4
            if event.type == pygame.KEYDOWN and event.key == pygame.K_0:
                move_on = False
                return 5
        pos = symbols[0].get_rect().move(530-105*length,5)
        linepos = 0
        for symbol in used_list:
            screen.blit(symbols[symbol+offset],pos)
            linepos += 1
            if linepos == HighlightNum:
                highlight_position = pos
            if pos.collidepoint(last_click_pos):
                return linepos + 6
            if linepos % length == 0:
                pos = pos.move(-210*length, 210)
            pos = pos.move(210,0)
        if highlight_position and can_edit:
            pygame.draw.rect(screen,(250,250,0),highlight_position, 5)
        pygame.display.flip()
Highest_level = 0
start_time = time.time()
for settings in [[2,2,1],[2,3,1],[2,4,1],[2,5,1],[3,4,1],[4,4,1],[4,5,1],[3,4,2],[3,5,2],[4,5,2],[4,4,3],[3,5,4],[4,5,4]]:
    Height = settings[0]
    Width = settings[1]
    Screens = settings[2]
    randnum = genrand(Height * Width * Screens)
    ansernum = genrand(Height * Width * Screens)
    section = 1
    MoveOn2 = True
    while MoveOn2:
        output = renderlist(False,ansernum[(section-1)*Width*Height:section*Width*Height],Width,-1,(255,255,255),None)
        if output <= Screens:
            section = output
        elif output == 6:
            MoveOn2 = False
    section = 1
    MoveOn2 = True
    Select = False
    output = 0
    while MoveOn2:
        output = renderlist(True,randnum[(section-1)*Width*Height:section*Width*Height],Width,-1,(240,240,240),output - 6)
        if output <= Screens:
            section = output
        elif output == 6:
            MoveOn2 = False
        elif output > 6:
            if Select:
                swap = randnum[Select]
                randnum[Select] = randnum[output - 7 + (Width + Height) * (section - 1)]
                randnum[output - 7 + (Width + Height) * (section - 1)] = swap
                Select = False
            else:
                Select = output - 7 + (Width + Height) * (section - 1)
    MoveOn2 = True
    if randnum == ansernum:
        MoveOn = True
        while MoveOn:
            screen.fill((0,250,0))
            for event in pygame.event.get():
                if event.type == pygame.QUIT: sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN: MoveOn = False
            pygame.display.flip()
    else:
        MoveOn2 = True
        while MoveOn2:
            MoveOn = True
            while MoveOn:
                output = renderlist(False, ansernum[(section - 1) * Width * Height:section * Width * Height], Width, -1,(255, 50,0), None)
                if output <= Screens:
                    section = output
                elif output == 6:
                    MoveOn2 = False
                    MoveOn = False
                elif output == 5:
                    MoveOn = False
            MoveOn = True
            while MoveOn:
                output = renderlist(False, randnum[(section - 1) * Width * Height:section * Width * Height], Width, -1,(255, 0, 0), None)
                if output <= Screens:
                    section = output
                elif output == 6:
                    MoveOn2 = False
                    MoveOn = False
                elif output == 5:
                    MoveOn = False
    if not MoveOn2:
        break
    else:
        Highest_level += 1
print(Highest_level)
print(time.time() - start_time)