import random,pygame,sys
import time

pygame.init()
SIZE = 400 # length and width of the symbols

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
def renderlist(can_edit,used_list,length,back,highlight_num,gray_list):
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
        pos = symbols[0].get_rect().move(((SIZE * 6 + 10)-SIZE*(length))*0.5 ,5)
        linepos = 0
        for symbol in used_list:
            screen.blit(symbols[symbol-1],pos)
            if gray_list:
                if gray_list[linepos] == 1:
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

Highest_level = 0
start_time = time.time()
end_time = start_time
for settings in [[2,2,1],[2,3,1],[2,4,1],[2,5,1],[3,4,1],[4,4,1],[4,5,1],[3,4,2],[3,5,2],[4,5,2],[4,4,3],[3,5,4],[4,5,4]]:
    Height = settings[0]
    Width = settings[1]
    Screens = settings[2]
    randnum = genrand(80)[0:Height * Width * Screens]
    shufflenum = genrand(Height * Width * Screens)
    answernum = []
    gray_list = []
    for number in range(Height * Width * Screens):
        answernum.append(randnum[shufflenum[number]-1])
        gray_list.append(0)
    section = 1
    MoveOn2 = True
    while MoveOn2:
        output = renderlist(False,answernum[(section-1)*Width*Height:section*Width*Height],Width,(255,255,255),None,False)
        if output <= Screens:
            section = output
        elif output == 6:
            MoveOn2 = False
    section = 1
    MoveOn2 = True
    Select = False
    output = 0
    while MoveOn2:
        output = renderlist(True,randnum[(section-1)*Width*Height:section*Width*Height],Width,(240,240,240),output - 6,gray_list[(section-1)*Width*Height:section*Width*Height])
        if output <= Screens:
            section = output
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
    MoveOn2 = True
    if randnum == answernum:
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
                output = renderlist(False, answernum[(section - 1) * Width * Height:section * Width * Height], Width,(255, 50,0), None,False)
                if output <= Screens:
                    section = output
                elif output == 6:
                    MoveOn2 = False
                    MoveOn = False
                elif output == 5:
                    MoveOn = False
            MoveOn = True
            while MoveOn:
                output = renderlist(False, randnum[(section - 1) * Width * Height:section * Width * Height], Width,(255, 0, 0), None,False)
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
        end_time = time.time()
print(Highest_level)
if not end_time==start_time:
    print(end_time - start_time)