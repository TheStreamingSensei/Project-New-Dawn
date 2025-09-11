
#Code for the character images to dim or light up when speaking currently in dialogue
image i_maincharacter = At('placeholder3better', sprite_highlight('maincharacter'))
image i_grandma = At('placeholder1', sprite_highlight('grandma'))
image i_grandpa = At('placeholder4', sprite_highlight('grandpa'))



#Code to use that will dim the background
image halfblack = "#00000088"

#Code to define what the character's text will look like and to help with formatting for the auto-highlight plugin
define character_maincharacter = Character('Main Character', image='i_maincharacter', callback=name_callback, cb_name='maincharacter', color='#FFAE42')
define character_grandma = Character('Grandma', image='i_grandma', callback=name_callback, cb_name='grandma', color='#FF0000')
define character_tbo = Character('TBO', image='i_tbo', callback=name_callback, cb_name='tbo', color='#2bff00')
define character_grandpa = Character('Grandpa', image='i_grandpa', callback=name_callback, cb_name='grandpa', color='#5601c5')

#Code for the narrator
image i_tbo = At('placeholder2', sprite_highlight('tbo'))
define narrator = Character('Narrator', callback=name_callback, cb_name=None)

#Code to be used so that the position of the character can be either on the left or right of the screen
define characterleft = Position(xpos=200)
define characterright = Position(xpos=1500)

label start: 

    narrator "This is a work of fiction. Names, characters, businesses, places, 
    events and incidents are either the products of the author's imagination or used 
    in a fictitious manner. Any resemblance to actual persons, living or dead, or 
    actual events is purely coincidental"

    scene bg blackwhite placeholder

    show i_tbo at Position(xpos=-200):
        zoom 0.5

    character_tbo "And thanks for watching how to-"

    hide i_tbo
    scene bg room placeholder with hpunch
    show halfblack
    pause 0.2
    hide halfblack
    pause 0.2
    show halfblack
    
    show i_maincharacter at characterleft
    show i_grandma at Position(ypos=-100, xpos=1000):
        zoom 0.5
    show i_grandpa at Position(ypos=1000, xpos=1000)

    character_maincharacter "What happened?"
    character_maincharacter "Did the power go out again?"
    character_grandma "I'm sure it's nothing sweetie."
    character_grandpa "I'll check the breaker outside."
    hide i_grandpa
    character_grandma "Let me go get some candles."
    hide i_grandma
    character_maincharacter "..."



label choices:

    character_maincharacter "How are you doing on this fine day?"

menu:
    "Far out dude":
        jump choices1_a

    "Totally a bummer":
        jump choices1_b

label choices1_a:
    character_maincharacter "If that is thine choice, then so be it."
    character_maincharacter "You will suffer in an endless agony."
    character_maincharacter "The light will never see your face even through the moon's reflection."
    character_grandma "Could I get a chicken nugget happy meal?"
    jump choices1_common

label choices1_b:
    character_maincharacter "Why would you ever say such a thing?"
    character_maincharacter "The world is raining, just so it can drown you out."
    character_maincharacter "You will never grow up to see the outside."
    character_maincharacter "You will stay here like a locked up animal."
    character_grandma "Skibidi"
    jump choices1_common

label choices1_common:
    character_maincharacter "This will be the end of the visual novel test for Project New Dawn."
    character_grandma "Thanks so much for testing it out"

