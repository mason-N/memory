import random,pygame,sys
import time

pygame.init()
SIZE = 60 # length and width of the symbols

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
gray_layer = pygame.Surface((SIZE * 56 + 5,SIZE * 5 + 5), pygame.SRCALPHA)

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
def renderlist(can_edit,used_list,length,back,highlight_num,gray_list_input,gray_lock_input,end_time):
    move_on = True
    last_click_pos = (0, 0)
    highlight_position = None
    gray_layer.fill((255,255,255,0))
    while move_on:
        if end_time < time.time():
            return 6
        screen.fill(back)
        for event in pygame.event.get():
            if event.type == pygame.QUIT: sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and can_edit: last_click_pos = event.pos
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                return 6
            if event.type == pygame.KEYDOWN and event.key == pygame.K_1:
                return 1
            if event.type == pygame.KEYDOWN and event.key == pygame.K_2:
                return 2
            if event.type == pygame.KEYDOWN and event.key == pygame.K_3:
                return 3
            if event.type == pygame.KEYDOWN and event.key == pygame.K_4:
                return 4
            if event.type == pygame.KEYDOWN and event.key == pygame.K_0:
                return 5
        linepos = 0
        heightpos = 0
        fullpos = 0
        if type(length[heightpos]) == int:
            Current_length = length[heightpos]
        else:
            Current_length = 0
        pos = symbols[0].get_rect().move(((SIZE * 6 + 10)-SIZE*Current_length)*0.5 ,5)
        while (fullpos < len(used_list)) or (heightpos < len(length)):
            if linepos == Current_length:
                if type(length[heightpos]) == str:
                    draw_string = length[heightpos]
                    text = pygame.font.SysFont("monospace", 24).render(draw_string.format(end_time - time.time()), True, (0, 0, 0))
                    screen.blit(text, pos.move(text.get_width() / -2,0))
                linepos = 0
                pos = pos.move(-SIZE * Current_length * 0.5, SIZE)
                heightpos += 1
                if heightpos < len(length):
                    if type(length[heightpos]) == int:
                        Current_length = length[heightpos]
                    else:
                        Current_length = 0
                    pos = pos.move(-SIZE * Current_length * 0.5, 0)
            else:
                screen.blit(symbols[used_list[fullpos]-1],pos)
                if gray_list_input:
                    if gray_list_input[fullpos] == 1:
                        if gray_lock_input[fullpos] == 1:
                            pygame.draw.rect(gray_layer, (128,255,128,128), pos)
                        else:
                            pygame.draw.rect(gray_layer, (128,128,128,128), pos)
                linepos += 1
                fullpos += 1
                if fullpos == highlight_num:
                    highlight_position = pos
                if pos.collidepoint(last_click_pos):
                    return fullpos + 6
                pos = pos.move(SIZE,0)
        if highlight_position and can_edit:
                pygame.draw.rect(screen,(250,250,0),highlight_position, 5)
        screen.blit(gray_layer,(0,0))
        pygame.display.flip()
renderlist(False,[1,2,3,4,5,6,7,8,9,10],[1,2,"yo {:.2f}","yo yo",3,4],(255,255,255),False,[0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0],time.time()+40,)
Difficulty = -0.5
life = 3
Easy = []
Medium = []
Hard = []
Insane = []
Nightmare = []
while True:
    if life <= 0:
        Difficulty -= 0.6
    else:
        Difficulty += 1
    if Difficulty < 1:
        Difficulty = 0.5
        level = [[[4,"memorize then enter"], 20, 0,"re-create the pattern"]]
        rand_list = genrand(13)[:7]
        #for i in rand_list:
            #level.append(Easy[i])
    elif Difficulty >= 1 and Difficulty < 2:
        level = 0
    elif Difficulty >= 2 and Difficulty < 3:
        level = 0
    elif Difficulty >= 3 and Difficulty < 4:
        level = 0
    elif Difficulty >= 4:
        level = 0
    life = 3
    mercy = 0
    for settings in level:
        if life <= 0:
            break
        white_symbol_total = 0
        black_symbol_total = 0
        blue_symbol_total = 0
        purple_symbol_total = 0
        symbol_total = 0
        layer_pos = 0
        Layers = settings[0]
        for layer in Layers:
            if layer_pos < 5 and type(layer) == int:
                white_symbol_total += layer
            elif layer_pos < 10 and type(layer) == int:
                black_symbol_total += layer
            elif layer_pos < 15 and type(layer) == int:
                blue_symbol_total += layer
            elif layer_pos < 20 and type(layer) == int:
                purple_symbol_total += layer
            if type(layer) == int:
                symbol_total += layer
            layer_pos += 1
        Finish_time = settings[1] + time.time()
        life += settings[2]
        randnum = genrand(80)[0:symbol_total]
        shufflenum = genrand(symbol_total)
        answernum = []
        gray_list = []
        gray_lock = []
        panel_start = 0
        panel_end = white_symbol_total
        panel = 0
        for number in range(symbol_total):
            answernum.append(randnum[shufflenum[number]-1])
            gray_list.append(0)
            gray_lock.append(0)
        section = 1
        MoveOn2 = True
        back_c = (255,255,255)
        while MoveOn2:
            output = renderlist(False,answernum[panel_start:panel_end],Layers[panel*5:panel*5+5],back_c,None,False,gray_lock,Finish_time)
            if output == 1 :
                back_c = (255,255,255)
                panel_start = 0
                panel_end = white_symbol_total
                panel = 0
            elif output == 2 and black_symbol_total > 0:
                back_c = (0,0,0)
                panel_start = white_symbol_total
                panel_end = white_symbol_total+black_symbol_total
                panel = 1
            elif output == 3 and blue_symbol_total > 0:
                back_c = (0,0,255)
                panel_start = white_symbol_total+black_symbol_total
                panel_end = white_symbol_total+black_symbol_total+blue_symbol_total
                panel = 2
            elif output == 4 and purple_symbol_total > 0:
                back_c = (128,128,255)
                panel_start = white_symbol_total+black_symbol_total+blue_symbol_total
                panel_end = white_symbol_total+black_symbol_total+blue_symbol_total+purple_symbol_total
                panel = 3
            elif output == 6:
                MoveOn2 = False
        section = 1
        Select = False
        output = 0
        back_c = (240,240,240)
        Finish_time += 600
        panel_start = 0
        panel_end = white_symbol_total
        panel = 0
        for layer in Layers:
            if type(layer) == str:
                Layers[Layers.index(layer)] = settings[3]
        while True:
            MoveOn2 = True
            output = renderlist(True,randnum[panel_start:panel_end],Layers[panel*5:panel*5+6],back_c,output - 6,gray_list[panel_start:panel_end],gray_lock[panel_start:panel_end],Finish_time)
            if output == 1 :
                back_c = (240,240,240)
                panel_start = 0
                panel_end = white_symbol_total
                panel = 0
            elif output == 2 and black_symbol_total > 0:
                back_c = (0,0,0)
                panel_start = white_symbol_total
                panel_end = white_symbol_total+black_symbol_total
                panel = 1
            elif output == 3 and blue_symbol_total > 0:
                back_c = (0,0,255)
                panel_start = white_symbol_total+black_symbol_total
                panel_end = white_symbol_total+black_symbol_total+blue_symbol_total
                panel = 2
            elif output == 4 and purple_symbol_total > 0:
                back_c = (128,128,255)
                panel_start = white_symbol_total+black_symbol_total+blue_symbol_total
                panel_end = white_symbol_total+black_symbol_total+blue_symbol_total+purple_symbol_total
                panel = 3
            elif output == 6:
                MoveOn2 = False
            elif output > 6:
                if Select:
                    if Select-1 == output - 7 + panel_start:
                        if gray_list[Select-1] == 0:
                            gray_list[Select-1] = 1
                        else:
                            gray_list[Select-1] = 0
                        Select = False
                    else:
                        if gray_list[Select-1] == 0 and gray_list[output - 7 + panel_start] == 0:
                            swap = randnum[Select-1]
                            randnum[Select-1] = randnum[output - 7 + panel_start]
                            randnum[output - 7 + panel_start] = swap
                            Select = False
                        else:
                            Select = False
                else:
                    Select = output - 6 + panel_start
            for gray in range(symbol_total):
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
                    if mercy == 0 and not life <= 0:
                        for compare in range(symbol_total):
                            if randnum[compare] == answernum[compare]:
                                gray_lock[compare] = 1
                                gray_list[compare] = 1
                        mercy = 1
                    else:
                        mercy = 0
                        break