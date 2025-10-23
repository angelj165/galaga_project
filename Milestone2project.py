"""
This is Brooklyn and Angel's milestone 2 submission of Galaga. 

Here is the link to the video:


## Galaga Features
# Milestone 1
[X] Spaceship exists
[X] Spaceship moves
[X] Holding keys
[X] Screen limits
# Milestone 2
[X] Aliens exist
[X] Aliens move
[X] Aliens wrap
[X] Aliens reset
[X] Aliens hurt
# Milestone 3
[ ] Shoot lasers
[ ] Lasers move
[ ] Offscreen lasers
[ ] Lasers hurt
[ ] Game over
[ ] Show stats
# Extra Credit
[ ] Explosions
[ ] Menus
[ ] Items
[ ] Tractor Beams

I used some additional images though, you can find them on this imgur page: 

"""

from dataclasses import dataclass
from designer import *
from random import randint


SPEEDY = 5
MAX_STARS = 6
LIVES = 3
   
@dataclass
class Galaga:
    baby: DesignerObject
    super_babyspeed: int
    lefty: bool
    righty: bool
    stars: list[DesignerObject]
    top: bool
    star_speedy: int
    lives: int
    explosion:[DesignerObject]
    counter: DesignerObject
    
    
background_image("https://wallpapers.com/images/featured/incredibles-2-background-cjg4mkqrjy2k2zyw.jpg")

def create_baby() -> DesignerObject:
    '''
    This function creates the emoji baby
    
    Args:
        
    
    return:
        DesignerObject: The baby emoji is being returned
    '''
    baby = emoji("baby")
    baby.y = get_height()//1.2
    baby.flip_x = True
    return baby

def move_baby(galaga: Galaga):
    '''
    This function insures the baby to move left and right at the intital speed of 5 
    
    Args:
        galaga: Galaga(dataclass)
    
    return:
    '''
    if galaga.lefty == True:
        galaga.baby.x -= SPEEDY
    if galaga.righty == True:
        galaga.baby.x += SPEEDY
        
def baby_goingleft(galaga: Galaga):
    '''
    The function helps the baby to go to left on the x-axis at the speed of 5
    
    Args:
        galaga: Galaga(dataclass)
    
    return:
    '''
    galaga.super_babyspeed = -SPEEDY
    galaga.baby.x = False
    
def baby_goingright(galaga: Galaga):
    '''
    The function helps the baby to go to right on the x-axis at the speed of 5
    
    Args:
        galaga: Galaga(dataclass)
    
    return:
    '''
    galaga.super_babyspeed = SPEEDY
    galaga.baby.x = True
    
def pressed_baby(galaga: Galaga, key: str):
    '''
    This function insures when either that the baby wont move until a key is pressed.
    If the left key arrow is pressed, then the baby will only move left when you press the left key
    If the right key arrow is pressed, then the baby will only move right when you press the right key
    
    Args:
        galaga: Galaga(dataclass)
        key: str
    
    return:
    '''
    if key == "left":
        galaga.lefty = True
    if key == "right":
        galaga.righty = True
        
def released_baby(galaga: Galaga, key: str):
    '''
    This function makes sure when none of the keys are pressed, the baby emoji does not move.
    
    Args:
        galaga: Galaga(dataclass)
        key: str
    
    return:
    '''
    if key == "left":
        galaga.lefty = False
    if key == "right":
        galaga.righty = False        

def baby_onscreen(galaga: Galaga):
    '''
    This function allows the baby to stay on the screen. The baby emoji will not go off the screen when it touches the edges.
    It stops once it touches the edges of the screen
    
    Args:
        galaga: Galaga(dataclass)
        
    return:
    '''
    if galaga.baby.x > get_width():
        galaga.righty = False
    if galaga.baby.x < 0:
        galaga.super_babyspeed = SPEEDY
        baby_goingright(galaga)
    
def create_stars()-> DesignerObject:
    '''
    This function creates the star emoji, which is the alien in this case
    
    Args:
    
    return: DesignerObject
    
    '''
    star = emoji("🌟")
    star.y = 0
    star.x = randint(0,800)
    return star  

def multiple_stars(galaga: Galaga):
    '''
    This function ables the game to have max stars of a range of 6, but
    they are positioned in random spots on the screen. However, the
    galaga.stars.append makes the stars be position on the same line
    in a row like a list.
    
    Args:
        galaga: Galaga(dataclass)
    
    return:
    
    '''
    random_stars = randint(1,6) == 6 and not galaga.stars  
    for star in range(MAX_STARS):
        if random_stars: 
            galaga.stars.append(create_stars())
        
def move_stars(galaga: Galaga):
    '''
    This function moves the star at the varible speed of SPEEDY
    
    Args:
        galaga: Galaga(dataclass)
    
    return:
    
    '''
    for star in galaga.stars:
        star.y += SPEEDY

def stars_comeback(galaga: Galaga):
    '''
    This fucntion ables the stars to wrap back
    
    Args:
        galaga: Galaga(dataclass)
    
    return:
    '''
    for star in galaga.stars:
        if star.y > get_height():
            star.y = 0
            
def create_explosion(x:int, y:int)-> DesignerObject:
    '''
    This creates the explosion emoji, and scales how big the
    explosion is suppode to be
    
    Args:
        x: int
        y: int
    return:
        DesignerObject
    '''
    explosion = emoji("💥")
    explosion.y = y
    explosion.x = x
    explosion.scale = .4
    return explosion

    
def fade_explode(galaga: Galaga):
    kept_explosion = []
    for explode in galaga.explosion:
        explode.alpha -= .1
        explode.scale += .3
        if explode.scale_x > 3:
            destroy(explode)
        else:
            kept_explosion.append(explode)
    galaga.explosion = kept_explosion

    

def baby_go(galaga: Galaga):
    '''
    This function checks if the stars and the baby collide, if
    they do the star gets destroyed and the player loses a life. The baby
    has a total of 3 lives(which a variable at the top named LIVES.
    
    Args:
        galaga: Galaga(dataclass)
        
    return:
    '''
    destroy_jack = []
    for star in galaga.stars:
        if colliding(star, galaga.baby):
            explode = create_explosion(galaga.baby.x, galaga.baby.y)
            galaga.explosion.append(explode)
            galaga.baby.x = get_width()//2
            destroy(star)
            galaga.lives -= 1
        else:
            destroy_jack.append(star)
    galaga.stars = destroy_jack
    
    
def update_lives(galaga):
    '''
    Update the lives, Everytime the baby is hit by the star it loses a life
    
    Args:
        galaga: Galaga(dataclass)
        
    return:
    
    '''
    galaga.counter.text = "Lives: " + str(galaga.lives)
    
def flash_game_over(world):
    """ Show the game over message """
    galaga.counter.text = "GAME OVER! Your score was " + str(galaga.lives)
    
def create_galaga() -> Galaga:
    return Galaga(create_baby(), SPEEDY, bool, bool, [], bool, SPEEDY, LIVES, [], text("white", "GAME OVER", 40, 100, 40))

#use when the functions to make your code visible
when("starting", create_galaga)
when("updating", move_baby)
when("typing", pressed_baby)
when("done typing", released_baby)
when("updating", baby_onscreen)
when("updating", multiple_stars)
when("updating", move_stars)
when("updating", stars_comeback)
when("updating", baby_go)
when("updating", fade_explode)
when("updating", update_lives)
start()
    