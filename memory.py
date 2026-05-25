import random,pygame,sys
import time

pygame.init()
SIZE = 100 # length and width of the symbols

#generate a random sequence of unique values one through n
def genrand(n):
    mem = []
    for i in range(1,n+1):
        shift = random.randint(0, i-1)
        mem.append(i)
        for _ in range(shift):
            j = mem[i - 1]
            mem[1:] = mem[0:i - 1]
            mem[0] = j
    return mem

#filling symbols with all 80 pictures
symbols = []
for s in range(80):
    if s < 10:
        symbols.append(pygame.transform.scale(pygame.image.load(f"tile_0{s}.png"),(SIZE-5,SIZE-5)))
    else:
        symbols.append(pygame.transform.scale(pygame.image.load(f"tile_{s}.png"),(SIZE-5,SIZE-5)))

screen = pygame.display.set_mode((SIZE * 6 + 5,SIZE * 5 + 5))
gray_layer = pygame.Surface((SIZE * 6 + 5,SIZE * 5 + 5), pygame.SRCALPHA)

#This function renders a list of symbols
#can_edit determines whether the user can interact with symbols
#used_list is exactly what it sounds like. It's a list of numbers which determines which symbols are drawn.
#length is how many symbols wide the function will draw there is no input for height. It just ends when it runs out of list.
#back is the background colour
#highlight_num is the position in a list for a symbol to be highlighted one-based
#will return numbers one through four if the user clicks the buttons one through four later, this will be used for
# multiple screens will return five if user click return, which will be used to check if the user moves forward in the
# game and will return six if you are clicks zero which will be used on ending screens to switch between input value and correct value
#values seven and higher show the position of a symbol the user click it's as you might have guessed seven based
#Will continue looping the game until an action has been taken
#gray_list this list will be combined with the used list to grey out certain symbols
def renderlist(can_edit,used_list,length,back,highlight_num,gray_list_input,gray_lock_input):
    move_on = True
    last_click_pos = (0, 0)
    highlight_position = None
    gray_layer.fill((255,255,255,0))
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
        pos = symbols[0].get_rect().move(((SIZE * 6 + 10)-SIZE*length)*0.5 ,5)
        linepos = 0
        for symbol in used_list:
            screen.blit(symbols[symbol-1],pos)
            if gray_list_input:
                if gray_list_input[linepos] == 1:
                    if gray_lock_input[linepos] == 1:
                        pygame.draw.rect(gray_layer, (128,255,128,128), pos)
                    else:
                        pygame.draw.rect(gray_layer, (128,128,128,128), pos)
            linepos += 1
            if linepos == highlight_num:
                highlight_position = pos
            if pos.collidepoint(last_click_pos):
                return linepos + 6
            if linepos % length == 0:
                pos = pos.move(-SIZE*length, SIZE)
            pos = pos.move(SIZE,0)
        if highlight_position and can_edit:
            pygame.draw.rect(screen,(250,250,0),highlight_position, 5)
        screen.blit(gray_layer,(0,0))
        pygame.display.flip()
Difficulty = -0.5
life = 3
while True:
    if life <= 0:
        Difficulty -= 0.6
    else:
        Difficulty += 1
    if Difficulty <= 1:
        Difficulty = 0.5
        level = [[2,2,1],[2,3,1],[2,2,2],[3,3,1],[2,3,1]]
    elif Difficulty >= 1 and Difficulty < 2:
        level = [[3,3,1],[2,2,2],[3,3,1],[3,4,1],[2,3,2]]
    elif Difficulty >= 2 and Difficulty < 3:
        level = [[3,4,1],[2,2,3],[3,3,1],[4,3,1],[4,4,1]]
    elif Difficulty >= 3 and Difficulty < 4:
        level = [[3,3,1],[2,3,2],[3,1,3],[4,4,1],[2,2,4]]
    elif Difficulty >= 4:
        level = [[4,5,1],[2,3,3],[2,2,2],[2,3,4],[3,3,3]]
    life = 3
    for settings in level:
        if life <= 0:
            break
        Height = settings[0]
        Width = settings[1]
        Screens = settings[2]
        randnum = genrand(80)[0:Height * Width * Screens]
        shufflenum = genrand(Height * Width * Screens)
        answernum = []
        gray_list = []
        gray_lock = []
        for number in range(Height * Width * Screens):
            answernum.append(randnum[shufflenum[number]-1])
            gray_list.append(0)
            gray_lock.append(0)
        section = 1
        MoveOn2 = True
        back_c = (255,255,255)
        while MoveOn2:
            output = renderlist(False,answernum[(section-1)*Width*Height:section*Width*Height],Width,back_c,None,False,gray_lock)
            if output <= Screens:
                section = output
                if output == 1:
                    back_c = (255,255,255)
                elif output == 2:
                    back_c = (0,0,0)
                elif output == 3:
                    back_c = (0,0,255)
                else:
                    back_c = (128,128,255)
            elif output == 6:
                MoveOn2 = False
        section = 1
        Select = False
        output = 0
        back_c = (240,240,240)
        while True:
            MoveOn2 = True
            output = renderlist(True,randnum[(section-1)*Width*Height:section*Width*Height],Width,back_c,output - 6,gray_list[(section-1)*Width*Height:section*Width*Height],gray_lock[(section-1)*Width*Height:section*Width*Height])
            if output <= Screens:
                section = output
                if output == 1:
                    back_c = (240,240,240)
                elif output == 2:
                    back_c = (0,0,0)
                elif output == 3:
                    back_c = (0,0,255)
                else:
                    back_c = (128,128,255)
            elif output == 6:
                MoveOn2 = False
            elif output > 6:
                if Select:
                    if Select-1 == output - 7 + (Width * Height) * (section - 1):
                        if gray_list[Select-1] == 0:
                            gray_list[Select-1] = 1
                        else:
                            gray_list[Select-1] = 0
                        Select = False
                    else:
                        if gray_list[Select-1] == 0 and gray_list[output - 7 + (Width * Height) * (section - 1)] == 0:
                            swap = randnum[Select-1]
                            randnum[Select-1] = randnum[output - 7 + (Width * Height) * (section - 1)]
                            randnum[output - 7 + (Width * Height) * (section - 1)] = swap
                            Select = False
                        else:
                            Select = False
                else:
                    Select = output - 6 + (Width * Height) * (section - 1)
            for gray in range(Height * Width * Screens):
                if gray_lock[gray] == 1:
                    gray_list[gray] = 1
            if not MoveOn2:
                if randnum == answernum:
                    MoveOn = True
                    while MoveOn:
                        screen.fill((0,250,0))
                        for event in pygame.event.get():
                            if event.type == pygame.QUIT: sys.exit()
                            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN: MoveOn = False
                        pygame.display.flip()
                    break
                else:
                    life -= 1
                    if not 1 in gray_lock and not life <= 0:
                        for compare in range(Height * Width * Screens):
                            if randnum[compare] == answernum[compare]:
                                gray_lock[compare] = 1
                                gray_list[compare] = 1
                    else:
                        break