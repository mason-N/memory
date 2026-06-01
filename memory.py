import random,pygame,sys
import time

pygame.init()
SIZE = 150 # length and width of the symbols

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
def renderlist(can_edit,used_list,length,back,highlight_num,gray_list_input,gray_lock_input,end_time,text_color):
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
                    text_size = round(SIZE / 3)
                    text = pygame.font.SysFont("monospace", text_size).render(draw_string.format(end_time - time.time(),life), True, text_color)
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
Difficulty = -0.1
life = 3
Easy = [[[2,2,"enter to continue life:{1:.0f}"],600,0.3,[]],[[3,3,"enter to continue life:{1:.0f}"],600,0.3,[]],
        [[2,2,2,"enter to continue life:{1:.0f}"],600,0.3,[]],[[1,2,3,"enter to continue life:{1:.0f}"],600,0.3,[]],
        [[3,2,1,"enter to continue life:{1:.0f}"],600,0.3,[]],[[1,3,1,"enter to continue life:{1:.0f}"],600,0.3,[]],
        [[1,3,3,1,"enter to continue life:{1:.0f}"],600,0.3,[]],[[2,4,2,"enter to continue life:{1:.0f}"],600,0.3,[]],
        [[1,2,3,4,"enter to continue life:{1:.0f}"],600,0.3,[]],[[3,3,3,"enter to continue life:{1:.0f}"],600,0.3,[]],
        [[2,3,4,"enter to continue life:{1:.0f}"],600,0.3,[]],[[1,2,3,2,"enter to continue life:{1:.0f}"],600,0.3,[]]]
Medium = [[[2,2,"time:{0:.2f} life:{1:.0f}"],15,0.3,[]],[[3,3,"time:{0:.2f} life:{1:.0f}"],25,0.3,[]],
        [[1,2,"time:{0:.2f} life:{1:.0f}",2,1],25,0.3,[]],[["time:{0:.2f} life:{1:.0f}",1,2,3],25,0.3,[]],
        [[4,"time:{0:.2f} life:{1:.0f}",4],35,0.3,[]],[[3,1,"time:{0:.2f} life:{1:.0f}",1,3],35,0.3,[]],
        [[2,2,"time:{0:.2f} life:{1:.0f}",2,2],35,0.3,[]],[[1,2,3,4,"time:{0:.2f} life:{1:.0f}"],50,0.3,[]],
        [[1,2,"time:{0:.2f} life:{1:.0f}",3,4],50,0.3,[]],[[3,3,3,"time:{0:.2f} life:{1:.0f}"],50,0.3,[]],
        [[6,4,2,"time:{0:.2f} life:{1:.0f}"],60,0.3,[]],[[2,4,"time:{0:.2f} life:{1:.0f}",4,2],60,0.3,[]]]
Hard = [[[2,2,"time:{0:.2f} life:{1:.0f}",0,0,2,2,"time:{0:.2f} life:{1:.0f}",0,0],25,0.3,[]],[[4,3,2,1,"time:{0:.2f} life:{1:.0f}"],33,0.3,[]],
        [[1,2,3,2,1,"time:{0:.2f} life:{1:.0f}"],30,0.3,[]],[["time:{0:.2f} life:{1:.0f}",2,2,0,0,"time:{0:.2f} life:{1:.0f}",2,2,0,0,"time:{0:.2f} life:{1:.0f}",2,2,0,0],40,0.3,[]],
        [[0,0,"time:{0:.2f} life:{1:.0f}",1,2,0,0,"time:{0:.2f} life:{1:.0f}",1,2,0,0,"time:{0:.2f} life:{1:.0f}",1,2,0,0,"time:{0:.2f} life:{1:.0f}",1,2],40,0.3,[]],[[1,0,0,"time:{0:.2f} life:{1:.0f}",0,2,2,0,"time:{0:.2f} life:{1:.0f}",0,3,3,3,"time:{0:.2f} life:{1:.0f}",0],50,0.3,[]],
        [[4,3,"time:{0:.2f} life:{1:.0f}",3,4],50,0.3,[]],[[1,2,3,4,5,"time:{0:.2f} life:{1:.0f}"],45,0.3,[]],
        [[4,4,4,4,"time:{0:.2f} life:{1:.0f}"],60,0.3,[]],[[3,3,"time:{0:.2f} life:{1:.0f}",0,0,3,3,"time:{0:.2f} life:{1:.0f}",0,0,3,3,"time:{0:.2f} life:{1:.0f}"],75,0.3,[]],
        [[4,0,"time:{0:.2f} life:{1:.0f}",0,4,4,0,"time:{0:.2f} life:{1:.0f}",0,4],60,0.3,[]],[[2,2,"time:{0:.2f} life:{1:.0f}",0,0,2,2,"time:{0:.2f} life:{1:.0f}",0,0,2,2,"time:{0:.2f} life:{1:.0f}",0,0,2,2,"time:{0:.2f} life:{1:.0f}",0,0],60,0.3,[]]]
Insane = [[[2,2,"time:{0:.2f} life:{1:.0f}",2,2],15,0.3,[]],[[3,3,3,"time:{0:.2f} life:{1:.0f}"],25,0.3,[]],
        [[2,3,"time:{0:.2f} life:{1:.0f}",3,2],25,0.3,[]],[["time:{0:.2f} life:{1:.0f}",1,2,3,4],25,0.3,[]],
        [[6,0,"time:{0:.2f} life:{1:.0f}",0,6],35,0.3,[]],[[3,3,"time:{0:.2f} life:{1:.0f}",0,0,0,0,"time:{0:.2f} life:{1:.0f}",3,3],35,0.3,[]],
        [[6,1,"time:{0:.2f} life:{1:.0f}",1,6],35,0.3,[]],[[2,2,"time:{0:.2f} life:{1:.0f}",2,2,2,2,"time:{0:.2f} life:{1:.0f}",2,2],50,0.3,[]],
        [[2,2,"time:{0:.2f} life:{1:.0f}",0,0,4,4,4,4,"time:{0:.2f} life:{1:.0f}"],50,0.3,[]],[[3,4,3,"time:{0:.2f} life:{1:.0f}",0,1,2,3,2,"time:{0:.2f} life:{1:.0f}"],50,0.3,[]],
        [["time:{0:.2f} life:{1:.0f}",1,2,3,0,"time:{0:.2f} life:{1:.0f}",1,2,3,0,"time:{0:.2f} life:{1:.0f}",1,2,3,0],60,0.3,[]],[[5,5,"time:{0:.2f} life:{1:.0f}",5,5],60,0.3,[]]]
Nightmare = [[[2,2,"time:{0:.7f} life:{1:.0f} >:D"],2,0.6,[]],[[5,5,"time:{0:.7f} life:{1:.0f} >:D",5,5],20,0.6,[]],[[1,"check Page 2 >:D",0,0,0,6,6,6,6,6],120,0.6,[]],[["oh, I forgot to build this level"],5,0.6,[]]]
Tutorial = 1
start_time = time.time()
fails = 0
end = False
while True:
    if end:
        break
    if life <= 0:
        Difficulty -= 0.6
        renderlist(False, [], ["", "the Game has gotten easier","Press enter to continue"], (255, 100, 100), False, [], [], time.time() + 15,(0,0,0))
        fails += 1
    else:
        Difficulty += 1
    if Difficulty < 1:
        Difficulty = 0.5
        level = [[[4,"memorize the pattern","Press enter when ready",""], 600, 0.3,["click two symbols to swap","re-create the original pattern","Press enter when ready"]],[[2,2,"memorize the pattern","Press enter when ready"],600,0.3,["double click to lock a symbol","Press enter when ready"]]]
        rand_list = genrand(12)[:5]
        for i in rand_list:
            level.append(Easy[i-1])
        level.append([[4,3,"boss round life:{1:.0f}",3,2], 600, 0,["do you remember? >:D"]])
    elif Difficulty >= 1 and Difficulty < 2:
        level = [[[5,"you made it to","medium difficulty!","some levels will now have a","time limit: {0:.2f}"],100,0.3,[]]]
        rand_list = genrand(12)[:5]
        for i in rand_list:
            level.append(Medium[i-1])
        level.append([[4,4,"boss round life:{1:.0f}",4,4], 600, 0,["do you remember? >:D"]])
    elif Difficulty >= 2 and Difficulty < 3:
        level = [[["you made it to","hard difficulty!","Press '2'",1,2,2,1,"some levels will now be","multi page. 1,2,3,4 to navigate","time:{0:.2f} life:{1:.0f}"],90,0.3,[]]]
        rand_list = genrand(12)[:5]
        for i in rand_list:
            level.append(Hard[i-1])
        level.append([["boss round life:{1:.0f}",1,2,3,4,4,3,2,1,"boss round life:{1:.0f}"], 600, 0,["do you remember? >:D","life:{1:.0f}"]])
    elif Difficulty >= 3 and Difficulty < 4:
        level = [[[6,"you made it to","insane difficulty!","there's nothing important to","tell you about this one"],30,0.3,[]]]
        rand_list = genrand(12)[:5]
        for i in rand_list:
            level.append(Insane[i-1])
        level.append([[1,"boss round life:{1:.0f}",0,0,0,1,2,0,0,0,1,2,3,0,0,1,2,3,4], 600, 0,["do you remember? >:D"]])
    elif Difficulty >= 4:
        level = [[["you made it to", "nightmare difficulty!", "...",1],5,0.3,["it's the end of the line","","goodbye..."]]]
        rand_list = genrand(4)[:4]
        for i in rand_list:
            level.append(Nightmare[i - 1])
        end = True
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
        if life >= 3:
            life = 3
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
        MoveOn2 = True
        back_c = (255,255,255)
        text_color = (0,0,0)
        while MoveOn2:
            output = renderlist(False,answernum[panel_start:panel_end],Layers[panel*5:panel*5+5],back_c,None,False,gray_lock,Finish_time,text_color)
            if output == 1 :
                back_c = (255,255,255)
                panel_start = 0
                panel_end = white_symbol_total
                panel = 0
                text_color = (0, 0, 0)
            elif output == 2 and black_symbol_total > 0:
                back_c = (0,0,0)
                panel_start = white_symbol_total
                panel_end = white_symbol_total+black_symbol_total
                panel = 1
                text_color = (255, 255, 255)
            elif output == 3 and blue_symbol_total > 0:
                back_c = (0,0,255)
                panel_start = white_symbol_total+black_symbol_total
                panel_end = white_symbol_total+black_symbol_total+blue_symbol_total
                panel = 2
                text_color = (255, 255, 200)
            elif output == 4 and purple_symbol_total > 0:
                back_c = (128,128,255)
                panel_start = white_symbol_total+black_symbol_total+blue_symbol_total
                panel_end = white_symbol_total+black_symbol_total+blue_symbol_total+purple_symbol_total
                panel = 3
                text_color = (0, 0, 0)
            elif output == 6:
                MoveOn2 = False
        Select = False
        output = 0
        back_c = (240,240,240)
        Finish_time += 600
        panel_start = 0
        panel_end = white_symbol_total
        panel = 0
        text_color = (0, 0, 0)
        for new_text_num in range(len(settings[3])):
            double_text = settings[3][new_text_num]
            Completed_num = new_text_num
            for layer_num in range(len(Layers)):
                if type(Layers[layer_num]) == str:
                    if Completed_num > 0:
                        Completed_num -= 1
                    else:
                        Layers[layer_num] = double_text
                        break
        while True:
            MoveOn2 = True
            output = renderlist(True,randnum[panel_start:panel_end],Layers[panel*5:panel*5+5
                                                                    ],back_c,output - 6,gray_list[panel_start:panel_end],gray_lock[panel_start:panel_end],Finish_time,text_color)
            if output == 1 :
                back_c = (240,240,240)
                panel_start = 0
                panel_end = white_symbol_total
                panel = 0
                text_color = (0, 0, 0)
            elif output == 2 and black_symbol_total > 0:
                back_c = (0,0,0)
                panel_start = white_symbol_total
                panel_end = white_symbol_total+black_symbol_total
                panel = 1
                text_color = (255, 255, 255)
            elif output == 3 and blue_symbol_total > 0:
                back_c = (0,0,255)
                panel_start = white_symbol_total+black_symbol_total
                panel_end = white_symbol_total+black_symbol_total+blue_symbol_total
                panel = 2
                text_color = (255, 255, 200)
            elif output == 4 and purple_symbol_total > 0:
                back_c = (128,128,255)
                panel_start = white_symbol_total+black_symbol_total+blue_symbol_total
                panel_end = white_symbol_total+black_symbol_total+blue_symbol_total+purple_symbol_total
                panel = 3
                text_color = (0, 0, 0)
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
                    mercy = 0
                    renderlist(False,[],["that was correct!","Press enter to continue"],(0,255,0),None,False,[],time.time()+600,(0,0,0))
                    break
                else:
                    if Tutorial == 1:
                        renderlist(False,[],["that was incorrect","you lost a life","after a loss","corrected symbols are marked"],(255,255,255),False,[],[],time.time() + 15,(0,0,0))
                        renderlist(False,[],["if you lose twice in a row","you just skip the level","you can regain life","but the max is three"],(255,255,255),False,[],[],time.time() + 15,(0,0,0))
                        Tutorial = 0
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
if Difficulty > 4:
    renderlist(False, [], ["you beat nightmare mode", "...", "huh", ], (255, 255, 255), False, [], [], time.time()+10, (0, 0, 0))
    spam = time.time() + 1
    while time.time() < spam:
        renderlist(False,genrand(80)[0:15],[5,5,5],(255,255,255), False, [], [], time.time()+0.01, (0, 0, 0))
    renderlist(False, [], ["", "the Game has gotten easier", "Press enter to continue"], (255, 100, 100), False, [], [],
               time.time() + 15, (0, 0, 0))

renderlist(False, [], ["you failed nightmare mode!","well it's basically impossible.","so let's say this is","the end of the game","just in case you wanna know."], (255, 255, 255), False, [], [], time.time() + 30, (0, 0, 0))
renderlist(False, [], [f"you took {round(time.time() - start_time)} seconds",f"and failed {fails} times","bye {0:.0f}",":D"], (255, 255, 255), False, [], [], time.time() + 20, (0, 0, 0))