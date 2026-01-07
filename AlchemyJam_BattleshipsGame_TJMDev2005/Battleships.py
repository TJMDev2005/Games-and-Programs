#################
# Imported data #
#################

from tkinter import *
import tkinter as tk
from PIL import ImageTk, Image
import random

####################
# Reuseable Values #
####################

Block_height = 30
Block_width = 30
w1 = 300
h1 = 300
Xsnap = 0
Ysnap = 0
AIPossibleCoordinatesList = [15,45,75,105,135,165,195,225,255,285]
PlayerAttackedCoordinates =[]
global AIAttackedCoordinatesList
AIAttackedCoordinatesList = []
global AIUsedCoordinatesList
AIUsedCoordinatesList = []
global PlayerUsedCoordinatesList
PlayerUsedCoordinatesList = []
global TurnCount
TurnCount = 0
global PlayerShips
PlayerShips = 5
global EnemyShips
EnemyShips = 5
#BombCursor = Image.open('bomb.png')
#BombCursor = ImageTk.PhotoImage(BombCursor)



print("Loading Match...")
print("Please Wait...")
print("Game Loaded!")
print("Instructions:")
print("Left Click to reset the round")
print("Right Click a blue square to place a ship")
print("Right Click a red square to attack the enemy grid")

################
# Game Startup #
################

class GameWindow(tk.Tk):

    def __init__(self):        
    
        super().__init__()
        self.title("Battleships")
        self.geometry("400x700")
        self.label = tk.Label(self, text="Battleships - The Grid", font=("Merryweather", 15))
        self.label.pack()

        def AIAttack():
            AIAttackX = random.choice(AIPossibleCoordinatesList)
            AIAttackY = random.choice(AIPossibleCoordinatesList)
            AIAttackedCoordinates = str(AIAttackX) + str(',') + str(AIAttackY)
            if AIAttackedCoordinates not in AIAttackedCoordinatesList:
                AIAttackedCoordinatesList.append(AIAttackedCoordinates)
                if AIAttackedCoordinates in PlayerUsedCoordinatesList:
                    Player2Grid.create_oval([AIAttackX - 12, AIAttackY - 12, AIAttackX + 12, AIAttackY + 12], tag="Hit", fill="Orange", outline="Black")
                    print("AI sunk a ship at", AIAttackedCoordinates)
                    global PlayerShips
                    PlayerShips = PlayerShips - 1
                elif AIAttackedCoordinates not in PlayerUsedCoordinatesList:
                    Player2Grid.create_line([(AIAttackX - 12, AIAttackY - 12), (AIAttackX + 12, AIAttackY + 12)], tag="Miss", fill="Black")
                    Player2Grid.create_line([(AIAttackX + 12, AIAttackY - 12), (AIAttackX - 12, AIAttackY + 12)], tag="Miss", fill="Black")
                    print("AI attack missed at", AIAttackedCoordinates)
            elif AIAttackedCoordinates in AIAttackedCoordinatesList:
                AIAttack()
                    
        def DrawShip(event):

    #-----------X-axis--------------------------------------------------------------------

            if 0 < event.x <= 30:
                Xsnap = int('15')
            elif 30 < event.x <= 60:
                Xsnap = int('45')
            elif 60 < event.x <= 90:
                Xsnap = int('75')
            elif 90 < event.x <= 120:
                Xsnap = int('105')
            elif 120 < event.x <= 150:
                Xsnap = int('135')
            elif 150 < event.x <= 180:
                Xsnap = int('165')
            elif 180 < event.x <= 210:
                Xsnap = int('195')
            elif 210 < event.x <= 240:
                Xsnap = int('225')
            elif 240 < event.x <= 270:
                Xsnap = int('255')
            elif 270 < event.x <= 300:
                Xsnap = int('285')
            else:
                print("No X value")

    #-----------Y-Axis---------------------------------------------------------------

            if 0 < event.y <= 30:
                Ysnap = int('15')
            elif 30 < event.y <= 60:
                Ysnap = int('45')
            elif 60 < event.y <= 90:
                Ysnap = int('75')
            elif 90 < event.y <= 120:
                Ysnap = int('105')
            elif 120 < event.y <= 150:
                Ysnap = int('135')
            elif 150 < event.y <= 180:
                Ysnap = int('165')
            elif 180 < event.y <= 210:
                Ysnap = int('195')
            elif 210 < event.y <= 240:
                Ysnap = int('225')
            elif 240 < event.y <= 270:
                Ysnap = int('255')
            elif 270 < event.y <= 300:
                Ysnap = int('285')
            else:
                print("No X value")

            if event.x == event.x:

                Player2Grid.delete("ShipCompartment")
                Player2Grid.create_rectangle([(Xsnap - 12, Ysnap - 12), (Xsnap + 12, Ysnap + 12)], tag="ShipCompartment", fill="White")

                


        def DrawAttack(event):

    #-----------X-axis--------------------------------------------------------------------

            if 0 < event.x <= 30:
                Xsnap = int('15')
            elif 30 < event.x <= 60:
                Xsnap = int('45')
            elif 60 < event.x <= 90:
                Xsnap = int('75')
            elif 90 < event.x <= 120:
                Xsnap = int('105')
            elif 120 < event.x <= 150:
                Xsnap = int('135')
            elif 150 < event.x <= 180:
                Xsnap = int('165')
            elif 180 < event.x <= 210:
                Xsnap = int('195')
            elif 210 < event.x <= 240:
                Xsnap = int('225')
            elif 240 < event.x <= 270:
                Xsnap = int('255')
            elif 270 < event.x <= 300:
                Xsnap = int('285')
            else:
                print("No X value")

    #-----------Y-Axis---------------------------------------------------------------

            if 0 < event.y <= 30:
                Ysnap = int('15')
            elif 30 < event.y <= 60:
                Ysnap = int('45')
            elif 60 < event.y <= 90:
                Ysnap = int('75')
            elif 90 < event.y <= 120:
                Ysnap = int('105')
            elif 120 < event.y <= 150:
                Ysnap = int('135')
            elif 150 < event.y <= 180:
                Ysnap = int('165')
            elif 180 < event.y <= 210:
                Ysnap = int('195')
            elif 210 < event.y <= 240:
                Ysnap = int('225')
            elif 240 < event.y <= 270:
                Ysnap = int('255')
            elif 270 < event.y <= 300:
                Ysnap = int('285')
            else:
                print("No X value")

            if event.x == event.x:
                PlayerAttackXY = str(Xsnap) + str(',') + str(Ysnap)
                if PlayerAttackXY not in PlayerAttackedCoordinates:
                    global TurnCount
                    TurnCount = TurnCount + 1
                    print("Turn", TurnCount)
                    PlayerAttackedCoordinates.append(PlayerAttackXY)
                    if PlayerAttackXY in AIUsedCoordinatesList:
                        Player1Grid.create_oval([Xsnap - 12, Ysnap - 12, Xsnap + 12, Ysnap + 12], tag="Hit", fill="Orange", outline="Black")
                        print("Player sunk a ship at", PlayerAttackXY)
                        global EnemyShips
                        EnemyShips = EnemyShips - 1
                    elif PlayerAttackXY not in AIUsedCoordinatesList:
                        Player1Grid.create_line([(Xsnap - 12, Ysnap - 12), (Xsnap + 12, Ysnap + 12)], tag="Miss", fill="Black")
                        Player1Grid.create_line([(Xsnap + 12, Ysnap - 12), (Xsnap - 12, Ysnap + 12)], tag="Miss", fill="Black")
                        print("Player attack missed at", PlayerAttackXY)
                    AIAttack()
                                        
        def PlaceShip(event):
            global RemainingShips
            if RemainingShips != 0:

    #-----------X-axis--------------------------------------------------------------------

                if 0 < event.x <= 30:
                    Xsnap = int('15')
                elif 30 < event.x <= 60:
                    Xsnap = int('45')
                elif 60 < event.x <= 90:
                    Xsnap = int('75')
                elif 90 < event.x <= 120:
                    Xsnap = int('105')
                elif 120 < event.x <= 150:
                    Xsnap = int('135')
                elif 150 < event.x <= 180:
                    Xsnap = int('165')
                elif 180 < event.x <= 210:
                    Xsnap = int('195')
                elif 210 < event.x <= 240:
                    Xsnap = int('225')
                elif 240 < event.x <= 270:
                    Xsnap = int('255')
                elif 270 < event.x <= 300:
                    Xsnap = int('285')
                else:
                    print("No X value")

    #-----------Y-Axis---------------------------------------------------------------

                if 0 < event.y <= 30:
                    Ysnap = int('15')
                elif 30 < event.y <= 60:
                    Ysnap = int('45')
                elif 60 < event.y <= 90:
                    Ysnap = int('75')
                elif 90 < event.y <= 120:
                    Ysnap = int('105')
                elif 120 < event.y <= 150:
                    Ysnap = int('135')
                elif 150 < event.y <= 180:
                    Ysnap = int('165')
                elif 180 < event.y <= 210:
                    Ysnap = int('195')
                elif 210 < event.y <= 240:
                    Ysnap = int('225')
                elif 240 < event.y <= 270:
                    Ysnap = int('255')
                elif 270 < event.y <= 300:
                    Ysnap = int('285')
                else:
                    print("No X value")

                if event.x == event.x:
                    PlayerCoordinates = str(Xsnap) + str(',') + str(Ysnap)
                    if PlayerCoordinates in PlayerUsedCoordinatesList:
                        print("There is already a ship placed here, try placing a ship somewhere else")
                    elif PlayerCoordinates not in PlayerUsedCoordinatesList:
                        PlayerUsedCoordinatesList.append(PlayerCoordinates)
                        Player2Grid.create_rectangle([(Xsnap - 12, Ysnap - 12), (Xsnap + 12, Ysnap + 12)], tag="ShipEntity", fill="Black")
                        RemainingShips = RemainingShips - 1

        def AIShipPlacement(event):

            print("--------------------------------------------------------------------------------------------")
            print("New Round Starting...")
            print("Resetting...")
            print("Round Started!")
            print("--------------------------------------------------------------------------------------------")

            AIAttackedCoordinatesList.clear()
            AIUsedCoordinatesList.clear()
            PlayerAttackedCoordinates.clear()
            PlayerUsedCoordinatesList.clear()
            AICount = 0
            global RemainingShips
            RemainingShips = 5
            global TurnCount
            TurnCount = 0
            global PlayerShips
            PlayerShips = 4
            global EnemyShips
            EnemyShips = 4
            Player1Grid.delete('Miss')
            Player1Grid.delete('Hit')
            Player2Grid.delete('ShipEntity')
            Player2Grid.delete('Miss')
            Player2Grid.delete('Hit')
            while AICount != 5:
                AIShipX = random.choice(AIPossibleCoordinatesList)
                AIShipY = random.choice(AIPossibleCoordinatesList)
                AICoordinates = str(AIShipX) + str(',') + str(AIShipY)
                if AICoordinates not in AIUsedCoordinatesList:
                    AIUsedCoordinatesList.append(AICoordinates)
                    AICount = AICount + 1

                
        def UserMouseRed(event):
            if event.x == event.x:
                Player1Grid.delete('MouseTrack')
                Player1Grid.create_line([(event.x - 5, event.y), (event.x + 6, event.y)], tag="MouseTrack", fill="White")
                Player1Grid.create_line([(event.x, event.y + 5), (event.x, event.y - 6)], tag="MouseTrack", fill="White")
                # BombCursor.show([(event.x, event.y + 5), (event.x, event.y - 6)])#, tag="MouseTrack"

            

        def UserMouseBlue(event):    
            
            if event.x == event.x:
                Player2Grid.delete('MouseTrack')
                Player2Grid.create_rectangle([(event.x - 1, event.y - 1), (event.x + 1, event.y + 1)], tag="MouseTrack", outline="red")
                
        def create_grid1(event=None):
            
            Player1Grid.delete('grid_line') # Assuring that only the lines of the grid are 

            # Creating a verticle line per every 30 pixels
            for i in range(0, w1, 30):
                Player1Grid.create_line([(i, 0), (i, h1)], tag='grid_line')

            # Creating a horizontal line per every 30 pixels
            for i in range(0, h1, 30):
                Player1Grid.create_line([(0, i), (w1, i)], tag='grid_line')

            # Creating boxes in each grid space
            for i in range(0, w1, 30):
                for x in range(0, h1, 30):
                    GridBox1 = Player1Grid.create_rectangle([(w1, x), (i, h1)], tag='grid_Box', outline="black")


        def create_grid2(event=None):
            
            w2 = 300
            h2 = 300
            Player2Grid.delete('grid_line') # Assuring that only the lines of the grid are 

            # Creating a verticle line per every 30 pixels
            for i in range(0, w2, 30):
                Player2Grid.create_line([(i, 0), (i, h2)], tag='grid_line')

            # Creating a horizontal line per every 30 pixels
            for i in range(0, h2, 30):
                Player2Grid.create_line([(0, i), (w2, i)], tag='grid_line')

            # Creating boxes in each grid space
            for i in range(0, w2, 30):
                for x in range(0, h2, 30):
                    GridBox2 = Player2Grid.create_rectangle([(w2, x), (i, h2)], tag='grid_Box', outline="black")

        

        Player1Grid = tk.Canvas(self, height=300, width=300, bg='#E2817F', highlightbackground='black', highlightthickness=2)
        Player1Grid.pack(fill=tk.Y, expand=False)
        Player1Grid.bind('<Button-3>', AIShipPlacement)
        Player1Grid.bind('<Configure>', create_grid1)
        Player1Grid.bind('<Motion>', UserMouseRed)
        Player1Grid.bind('<Button-1>', DrawAttack)
                    
        Player2Grid = tk.Canvas(self, height=300, width=300, bg='#7FDFE2', highlightbackground='black', highlightthickness=2)
        Player2Grid.pack(fill=tk.Y, expand=False)
        Player2Grid.bind('<Configure>', create_grid2)
        Player2Grid.bind('<Motion>', UserMouseBlue)
        Player2Grid.bind('<Motion>', DrawShip)
        Player2Grid.bind('<Button-1>',PlaceShip)

if __name__ == "__main__":
    app = GameWindow()
    app.mainloop()
