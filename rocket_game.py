from tkinter import Tk, PhotoImage, Button, Label, Canvas, font, messagebox, Toplevel, simpledialog, Entry, OptionMenu, StringVar
from time import sleep, time
from random import randint as rand


# Initialising variables for the game
global pause
global cheatcode1
global cheatcode2
global custome
global resume


pause = False
cheatcode1 = False
cheatcode2 = False
custome = False
resume = False


difficulty_opt = ["Easy", "Moderate", "Challanging"]
Move_key = ["Space bar", "Up key"]


def play():
    global score, count, resume, game

    # Initialising variables inside the game function for creating the walls and moving it

    score = 0
    walls_speed = 30
    wall_top = []
    wall_down = []
    longs = (800, 0, 850, 250)
    x0 = 800
    x1 = 880
    y0 = 0
    y1 = 500
    gap = 150
    count = 0

    """ 
    two functions to move the rocket up (30 px) , the first using up key , the second using space bar in the keyboard 

    """
    def up_move(event):
        if pause == False:
            x = 0
            y = -30
            Gamecanvas.move(rocket, x, y)

    def space_up(event):
        if pause == False:
            x = 0
            y = -30
            Gamecanvas.move(rocket, x, y)

    """
    4 functions to control events of cheat codes , by pressing G or F it turns on and when not pressing the cheat code turns off 

    """

    def cheat1_on(event):
        global cheatcode1
        if cheatcode1 == False:
            cheatcode1 = True

    def cheat1_off(event):
        global cheatcode1
        if cheatcode1 == True:
            cheatcode1 = False

    def cheat2_on(event):
        global cheatcode2
        if cheatcode2 == False:
            cheatcode2 = True

    def cheat2_off(event):
        global cheatcode2
        if cheatcode2 == True:
            cheatcode2 = False

    """
    1st function to create the walls (up and down)  and store them in two lists 
    2nd function to move the shapes in both lists with chosen interval time 

    """

    def create_wall():
        global count
        if pause == False:
            if count < 100:
                random_long = rand(50, 350)
                cords_wall1 = (x0, y0, x1, random_long)
                cords_wall2 = (x0, random_long + gap, x1, y1)
                wall1 = Gamecanvas.create_rectangle(
                    cords_wall1, fill="#574037")
                wall2 = Gamecanvas.create_rectangle(
                    cords_wall2, fill="#574037")
                wall_top.append(wall1)
                wall_down.append(wall2)
                count += 1
        Game_window.after(walls_interval, create_wall)

    def walls_move():
        if pause == False:
            for n in range(0, len(wall_top)):
                Gamecanvas.move(wall_top[n], movment, 0)
                Gamecanvas.move(wall_down[n], movment, 0)

        Game_window.after(walls_speed, walls_move)

    # making the rocket fall down 2 px every 7 milliseconds

    def rocket_move():
        if pause == False and cheatcode2 == False:
            Gamecanvas.move(rocket, 0, 2)
            pos = Gamecanvas.coords(rocket)
            pos = pos + [pos[0] + 130, pos[1] + 60]
            if pos[1] >= 500:
                name_score_input()

        Game_window.after(7, rocket_move)

    # to detect if there is collision between the rocket and the walls

    def collision_detect():
        if pause == False and cheatcode1 == False:
            pos = Gamecanvas.coords(rocket)
            pos = pos + [pos[0] + 130, pos[1] + 60]
            for wall in wall_top:
                (walx0, waly0, walx1, waly1) = Gamecanvas.coords(wall)
                if walx0 <= pos[2] and walx1 >= pos[0] and waly1 >= pos[1]:
                    name_score_input()
                    break
            for wall in wall_down:
                (wal2x0, wal2y0, wal2x1, wal2y1) = Gamecanvas.coords(wall)
                if pos[2] >= wal2x0 and pos[3] >= wal2y0 and wal2x1 >= pos[0]:
                    name_score_input()
                    break

        Game_window.after(100, collision_detect)

    # scoring each time the rocket move between the walls

    def scoring():
        global score
        if pause == False:
            pos = Gamecanvas.coords(rocket)
            pos = pos + [pos[0] + 130, pos[1] + 60]
            for wall in wall_top:
                (walx0, waly0, walx1, waly1) = Gamecanvas.coords(wall)
                if pos[0] == walx1:
                    score += 1
                    break
        scorelabel.config(text="Score: " + str(score))
        Game_window.after(20, scoring)

    """
    storing the name that entered before the game to data file , if not ,assign anonymous to the score 
    then showing message box with the score
    """

    def name_score_input():
        leaderdata = open("leaderboard.txt", "a")
        if name_input:
            user = name_input

        else:
            user = "Anonymous"
        leaderdata.write(str(score) + "\n" + user+"\n")
        cheatcode1 = False
        cheatcode2 = False
        Game_window.destroy()
        Gameover = messagebox.showinfo(
            "GAME OVER", "Game Over! \n your score :" + str(score))
        resume = False

    # new window for the boss key , activate when pressing Enter in the keyboard

    def boss_key(event):
        global pause
        pause = True
        pause_button.destroy()
        restart_button.destroy()
        boss_window = Toplevel(Game_window)
        boss_window.title("hh")
        boss_window.geometry("2560x1600")
        BossCanvas = Canvas(boss_window, height=1600, width=2560)
        BossCanvas.pack()

        boss_background = PhotoImage(file="boss.png")
        BossCanvas.pack(fill="both", expand=True)
        BossCanvas.create_image(0, 0, image=boss_background, anchor="nw")

        boss_window.mainloop()

    # changing pause to true when pressing pause button and change it to unpause

    def pausing(ispausing):
        global pause
        if pause == False:
            pause = True
            pause_button.config(text="Unpause")

        else:
            pause_button.config(text="Pause")
            pause = False

    # deleting the window when the function is called

    def quit_game():
        Game_window.destroy()

    # checking if the name enterd is in the load data , then saving the score to resume it later in data file

    def save_game():
        global pause
        pause = True
        save_button.destroy()
        pause_button.destroy()
        restart_button.destroy()
        load_data_rd = open("loadgame.txt", "r+")
        load_data_list = (load_data_rd.read()).split()
        if name_input in load_data_list:
            new_name_input = simpledialog.askstring(
                "Rocket Mission ", "please enter new name : ", parent=window)
            user = new_name_input

        elif name_input:
            user = name_input
        else:
            user = "Anonymous"

        load_data_rd.write(" " + user + " " + str(score) + " ")
        load_data_rd.close()
        pause = False
        Game_window.destroy()

    # changing the window to be clear for the new game

    def restart():
        global score, count, rocket, pause

        Gamecanvas.delete(rocket)
        for i in wall_top:
            (walx0, waly0, walx1, waly1) = Gamecanvas.coords(i)
            if walx0 < 800:
                Gamecanvas.move(i, -800, 0)
        for j in wall_down:
            (wal2x0, wal2y0, wal2x1, wal2y1) = Gamecanvas.coords(j)
            if wal2x0 < 800:
                Gamecanvas.move(j, -800, 0)

        rocket = Gamecanvas.create_image(
            250, 200, anchor="nw", image=rocket_img)
        score = 0

    # changing the speed of rocket if it costmised

    if custome == False:
        movment = -3.5
        walls_interval = 4000
    else:
        if clicked2.get() == difficulty_opt[1]:
            movment = -5
            walls_interval = 2000
        elif clicked2.get() == difficulty_opt[2]:
            movment = -7
            walls_interval = 2000
        else:
            movment = -3.5
            walls_interval = 4000

    """
    if load previous game check if it's stored if not ask for new name and start new game 
    """

    if resume == True:
        if load_name:
            load_data = open("loadgame.txt", "r")
            readload = (load_data.read()).split()
            if load_name in readload:
                name_user = readload.index(load_name)
                name_input = load_name
                score = int(readload[name_user+1])
                load_data.close()
                resume = False
            else:
                name_input = simpledialog.askstring(
                    "Rocket Mission ", "Your name is not saved \n Please enter your name: ", parent=window)
                resume = False

    else:
        name_input = simpledialog.askstring(
            "Rocket Mission ", "Enter your name: ", parent=window)

    # creating the game window

    Game_window = Toplevel(window)
    Game_window.title("Rocket Mission")
    Game_window.geometry("800x500")

    # creating canvas for the game with same geometry if the window
    Gamecanvas = Canvas(Game_window, height=500, width=800)
    Gamecanvas.pack()

    # adding the background
    background = PhotoImage(file="background.png")
    Gamecanvas.pack(fill="both", expand=True)
    # we made the background from (0,0)and north west
    Gamecanvas.create_image(0, 0, image=background, anchor="nw")

    # adding the rocket image
    global rocket
    rocket_img = PhotoImage(file="rocket.png")
    rocket = Gamecanvas.create_image(250, 200, anchor="nw", image=rocket_img)

    # scoring text
    scorelabel = Label(Gamecanvas, fg="white",
                       text="Score: " + str(score), font="Times 22 bold")
    scorelabel.place(x=20, y=20)

    # Pause button call the pausing function
    pause_button = Button(Game_window, text="Pause", font="Helvetica 15  ",
                          bg="#470f0d", command=lambda: pausing(pause))
    pause_button.place(x=20, y=50)

    # save game and quit
    save_button = Button(Game_window, text="Save", font="Helvetica 15  ",
                         bg="#470f0d", command=lambda: save_game())
    save_button.place(x=20, y=80)

    # restart Button
    restart_button = Button(Game_window, text="Restart", font="Helvetica 15  ",
                            bg="#470f0d", command=lambda: restart())
    restart_button.place(x=20, y=110)

    # quit button
    quit_button = Button(Game_window, text="Quit", font="Helvetica 15  ",
                         bg="#470f0d", command=lambda: quit_game())
    quit_button.place(x=20, y=140)

    # calling the game function to start the game

    Game_window.after(5, scoring)
    Game_window.after(0, create_wall)
    Game_window.after(1, rocket_move)
    Game_window.after(10, collision_detect)
    Game_window.after(10, walls_move)

    """
    checking the customise state , if not customise then use the default variables for the key is up key
    """

    if custome == False:
        Game_window.bind('<Up>', up_move)
    else:
        if clicked1.get() == Move_key[0]:
            Game_window.bind('<space>', space_up)
        else:
            Game_window.bind('<Up>', up_move)

    # key event calling the function when pressing it

    Game_window.bind('<Return>', boss_key)
    Game_window.bind_all('<KeyPress-g>', cheat1_on)
    Game_window.bind_all('<KeyRelease-g>', cheat1_off)
    Game_window.bind_all('<KeyPress-f>', cheat2_on)
    Game_window.bind_all('<KeyRelease-f>', cheat2_off)

    Game_window.mainloop()


"""
leader board function creating new window 
"""


def leaderBoard():
    Leader_window = Toplevel(window)
    Leader_window.title("Leader board")
    Leader_window.geometry("800x500")
    Leader_window.configure(background='#063970')

    # for quiting the leader board window

    def quit_leader():
        Leader_window.destroy()

    # leader board content with title and reading the data from the file and ordring it

    leader_title = Label(Leader_window, text="Leader board list",
                         fg="white", bg="#401512", font="Helvetica 50 ")
    leader_title.place(x=200, y=30)    

    exit_leader = Button(Leader_window, text="Quit", font="Helvetica 40  ",
                         bg="#470f0d", command=lambda: quit_leader())
    exit_leader.place(x=320, y=400)

    with open('leaderboard.txt') as f:
        readdata = [line.rstrip() for line in f]
    # showing the leader for the first 4 leader
    lengthdata = int(len(readdata)/2)
    data_sort = sorted(readdata, reverse=True)
    score_sort = sorted(data_sort[lengthdata: (lengthdata*2)+1], reverse=True)
    # changing the scores in the list to int and sort it (descending order)
    scores_int = [eval(i) for i in score_sort]
    dec_score = sorted(scores_int, reverse=True)
    # changing the sorted scores to string
    scores_str = list(map(str, dec_score))
    for i in range(0, 4):
        # taking the index for the score
        score1 = readdata.index(scores_str[i])
        leader1 = Label(Leader_window, text=f"{i +1}.   {readdata[score1]}     |  {readdata[score1+1]}",
                        fg="white", bg="#063970", font="Times 30 ")
        leader1.place(x=260, y=150+(i*50))

    Leader_window.mainloop()


"""
cusomise with new top level window  
"""


def Customise():
    global custome
    custome = True

    def quit_leader():
        customise_window.destroy()

    customise_window = Toplevel(window)
    customise_window.title("Customise")
    customise_window.geometry("800x500")
    customise_window.configure(background='#063970')

    # cusomise window content (title , choices for the cusomise )

    customise_title = Label(customise_window, text="Customise",
                            fg="white", bg="#063970", font="Helvetica 50 ")
    customise_title.place(x=280, y=30)

    # first customise choice for the movement key

    customise_movement_key = Label(
        customise_window, text="Control movment key of the rocket: ", fg="white", bg="#063970", font="Helvetica 30 ")
    customise_movement_key.place(x=70, y=150)

    global clicked1

    clicked1 = StringVar()
    clicked1.set(Move_key[1])

    cusm_key = OptionMenu(customise_window, clicked1, *Move_key)
    cusm_key.place(x=600, y=165)

    # second customise choice for the defficulty

    customise_speed = Label(customise_window, text="The speed of the rocket: ",
                            fg="white", bg="#063970", font="Helvetica 30 ")
    customise_speed.place(x=70, y=250)

    global clicked2

    clicked2 = StringVar()
    clicked2.set(difficulty_opt[0])

    cusm_dif = OptionMenu(customise_window, clicked2, *difficulty_opt)
    cusm_dif.place(x=600, y=265)

    # quit button for the customise window
    exit_custom = Button(customise_window, text="Quit", font="Helvetica 40  ",
                         bg="#470f0d", command=lambda: quit_leader())
    exit_custom.place(x=320, y=400)

    customise_window.mainloop()

# function for main window setting


def configure_window():
    window.geometry("800x500")
    window.configure(background='#063970')
    window.title("Rocket Mission")

# asking for the name for saved game


def load_game():
    global load_name, resume
    resume = True
    load_name = simpledialog.askstring(
        "Rocket Mission ", "Enter your name: ", parent=window)
# quit the main window


def exit():
    window.destroy()


"""
main code when starting the game 
"""
window = Tk()
configure_window()


# main game title
main_text = Label(window, text="Rocket Mission", fg="#a19f9f",
                  bg="#063970", font="Helvetica 70 ")
main_text.place(x=150, y=10)

# Menu buttons
Play_button = Button(window, text="Play", font="Helvetica 45  ",
                     bg="#470f0d", command=lambda: play())
Play_button.place(x=320, y=120)
load_button = Button(window, text="Load Game", font="Helvetica 45  ",
                     bg="#470f0d", command=lambda: load_game())
load_button.place(x=245, y=200)
Customise_button = Button(window, text="Customise",
                          font="Helvetica 45", command=lambda: Customise())
Customise_button.place(x=260, y=280)
leaderboard_button = Button(window, text="Leader board",
                            font="Helvetica 45  ", bg="#470f0d", command=lambda: leaderBoard())
leaderboard_button.place(x=235, y=363)

exit_button = Button(window, text="Quit", font="Helvetica 40  ",
                     bg="#470f0d", command=lambda: exit())
exit_button.place(x=320, y=440)

# information about the game
hint_text = Label(window, text="Hint", fg="#5c0a19",
                  bg="#9c9c9c", font="Times 30 ")
hint_text.place(x=600, y=200)

hints1_txt = Label(window, text="Press F to stop the rocket from falling. ",
                   fg="white", bg="#063970", font="Times 13 ")
hints1_txt.place(x=550, y=240)
hints2_txt = Label(window, text="Press G to go behind the walls and not crashing. ",
                   fg="white", bg="#063970", font="Times 13 ")
hints2_txt.place(x=550, y=260)
hints3_txt = Label(window, text="Press Enter to switch for the Boss key.",
                   fg="white", bg="#063970", font="Times 13 ")
hints3_txt.place(x=550, y=280)


info_txt = Label(window, text="default key for the moving is Up key in the keyboard  ",
                 fg="#f0edf2", bg="#343236", font="Times 13 ")
info_txt.place(x=520, y=130)


window.mainloop()
