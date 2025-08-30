#Gui to python 
from tkinter import *
import random

def next_turn(row,col):
    global player
    if game_btns[row][col]['text']== "" and check_winner()==False:
        if player==players[0]:
            game_btns[row][col]['text']=player

            if check_winner()==False:
                player=players[1]
                Label.config(text=players[1]+" Turn")
            elif check_winner()==True:
                Label.config(text=players[0]+" wins!")
            elif check_winner()=='tie':
                Label.config(text="Tie, No winner!")
        elif player==players[1]:
            game_btns[row][col]['text']=player
            if check_winner()==False:
                player=players[0]
                Label.config(text=players[0]+" Turn")
            elif check_winner()==True:
                Label.config(text=players[1]+" wins!")
            elif check_winner()=='tie':
                Label.config(text="Tie, No winner!")


def check_winner():
    #check all three horizontal condition 
    for row in range(3):
        if game_btns[row][0]['text']==game_btns[row][1]['text']==game_btns[row][2]['text']!="":
            game_btns[row][0].config(bg="cyan")
            game_btns[row][1].config(bg="cyan")
            game_btns[row][2].config(bg="cyan")
            return True
     #check all three vrtical    
    for col in range(3):
        if game_btns[0][col]['text']==game_btns[1][col]['text']==game_btns[2][col]['text']!="":
            game_btns[0][col].config(bg="cyan")
            game_btns[1][col].config(bg="cyan")
            game_btns[2][col].config(bg="cyan")
            return True
     #check all diagonals 
        if game_btns[0][0]['text']==game_btns[1][1]['text']==game_btns[2][2]['text']!="":
            game_btns[0][0].config(bg="cyan")
            game_btns[1][1].config(bg="cyan")
            game_btns[2][2].config(bg="cyan")
            return True  
        elif game_btns[0][2]['text']==game_btns[1][1]['text']==game_btns[2][0]['text']!="":
            game_btns[0][2].config(bg="cyan")
            game_btns[1][1].config(bg="cyan")
            game_btns[2][0].config(bg="cyan")
            return True
        
    #if there are no empty spaces left
    if check_empty_spaces()==False:
        for row in range(3):
            for col in range(3):
                game_btns[row][col].config(bg='red')
        return "tie"     
    else:
        return False   

def check_empty_spaces():
    spance=9

    for row in range(3):
        for col in range(3):
            if game_btns[row][col]['text']!="":
                spance-=1
    if spance==0:
     return False
    else:
      return True        

def start_new_game():
    global player
    player = random.choice(players)
    Label.config(text=(player +" Turn "))


    for row in range(3):
        for col in range(3):
            game_btns[row][col].config(text="",bg="#F0F0F0")




# intialization of gui 
Window=Tk()
Window.title("Monstor-Of-Tic-Tac-Toe")
#sart code of tic-tac-toe
players=['x','o']
 #the next player 
player=random.choice(players)

game_btns=[
    [0,0,0],
    [0,0,0],
    [0,0,0]
]
Label=Label(text=(player+"Turn"),font=('consolas',40))
Label.pack(side="top")

restart_btn=Button(text="restart",font=('consolas',20),command=start_new_game)
restart_btn.pack(side="top")
btns_frame=Frame(Window)
btns_frame.pack()
for row in range(3):
    for col in range(3):
        game_btns[row][col]=Button(btns_frame,text="",font=('consolas',50),width=4,height=1,
                                   command=lambda row=row,col=col: next_turn(row,col))
        game_btns[row][col].grid(row=row,column=col)
Window.mainloop()

