#controlling and listening mouse and keyboard
#from pynput.mouse import Controller
from pynput.keyboard import Controller
def controlMouse():
    mouse=Controller()
    mouse.position=(10,20)
#controlMouse()

def controlkeyboard():
    keyboard=Controller()
    keyboard.type("I am awsome")
controlkeyboard()



