#imports
import time
import os
import sys

#initialise vars with default value
hours = 0
minutes = 0
seconds = 0
repeats = 1
message = "Pause"


#format error handeling
try:int(sys.argv[1]) + int(sys.argv[2]) + int(sys.argv[3])
except IndexError:
    print("Please give the time for the timer in the arguments \n Format: " + sys.argv[0] + " Hours Minutes Seconds Message")
    exit()
except ValueError:
    print("Please give the time for the timer in the arguments \n Format: " + sys.argv[0] + " Hours Minutes Seconds Message")
    exit()

try:message = str(sys.argv[4])
except IndexError:
    print("You can add your own message \n Format: " + sys.argv[0] + " Hours Minutes Seconds Message \n defaulted to 'Pause'")

hours = int(sys.argv[1])
minutes = int(sys.argv[2])
seconds = int(sys.argv[3])


#speichert die id der nachricht um diese später zu überschreiben (zu viele nachrichten können Gerät freezen)
id = os.system("notify-send -p Start")

while True:
    if(hours + minutes + seconds != 0):
        #hours + minutes + seconds
        time.sleep(60 * 60 * hours + 60 * minutes + seconds)
    else:
        time.sleep(2)

    #print("Pause")
    os.system("notify-send --icon=/usr/share/icons/Adwaita/symbolic/legacy/battery-empty-symbolic.svg -r " + str(id) + " " + message)