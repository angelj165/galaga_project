from dataclasses import dataclass
from bakery import assert_equal
from designer import *


SPEEDY = 5
   
@dataclass
class Galaga:
    baby: DesignerObject
    super_babyspeed: int
    lefty: bool
    righty: bool
    #x: int
    #y:int
    

def create_baby() -> DesignerObject:
    baby = emoji("baby")
    baby.y = get_height()//2
    baby.flip_x = True
    return baby

def move_baby(galaga: Galaga):
    if galaga.lefty == True:
        galaga.baby.x -= SPEEDY
    if galaga.righty == True:
        galaga.baby.x += SPEEDY
      
def pressed_baby(galaga: Galaga, key: str):
    if key == "left":
        galaga.lefty = True
    if key == "right":
        galaga.righty = True
        
def released_baby(galaga: Galaga, key: str):
    if key == "left":
        galaga.lefty = False
    if key == "right":
        galaga.righty = False
        
def baby_goingleft(galaga: Galaga):
    galaga.super_babyspeed = -SPEEDY
    
def baby_goingright(galaga: Galaga):
    galaga.super_babyspeed = SPEEDY


def baby_onscreen(galaga: Galaga):
    if galaga.lefty and galaga.baby.x == False:
        galaga.baby.x = SPEEDY
    if galaga.righty and galaga.baby.x == False:
        galaga.baby.x = SPEEDY
    
    
def create_galaga() -> Galaga:
    return Galaga(create_baby(), SPEEDY, bool, bool)

when("starting", create_galaga)
when("updating", move_baby)
when("typing", pressed_baby)
when("done typing", released_baby)
when("updating", baby_onscreen)
start()