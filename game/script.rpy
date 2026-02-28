transform button_size:
    zoom .2
screen detective_hud():
    # The Map Button
    imagebutton:
        xpos 50 ypos 50
        idle "map.png"
        at button_size
        action Show("map_links")

    # The Book Button
    imagebutton:
        xpos 1600 ypos 50
        idle "book.png"
        at button_size 
        action Show("book_page")
screen map_links():
    modal True
    add Solid("#000000cc") 
    
    vbox:
        align (0.5, 0.5)
        spacing 40
        
        text "WHERE TO INVESTIGATE?" size 60 xalign 0.5
        
        textbutton "jojo datebayo":
            xalign 0.5 text_size 40
            action [Hide("map_links"), Jump("jojosiwa")]
            
        textbutton "green is good":
            xalign 0.5 text_size 40
            action [Hide("map_links"), Jump("greenin")]
        textbutton "some dud":
            xalign 0.5 text_size 40
            action [Hide("map_links"), Jump("dudman")]
        textbutton "Close Map":
            xalign 0.5 text_size 40 text_color "#ff0000"
            action Hide("map_links")

screen book_page():
    modal True
    add Solid("#ffffff") 
    vbox:
        align (0.5, 0.4)
        spacing 15
        
        text "DETECTIVE NOTES:" color "#000" size 50 xalign 0.5
        text "------------------------" color "#000" xalign 0.5
        
        text "- The Kwin was hollowed out." color "#000" size 30
        text "- 0.3mm drill bit." color "#000" size 30
        text "- weird dust" color "#000" size 30
        
        null height 40
        
        text "WHO IS THE KILLER?" color "#ff0000" size 40 xalign 0.5
        
   
        textbutton "VOTE: JOJO":
            xalign 0.5
            text_color "#000"
            text_hover_color "#ff0000"
            action [Hide("book_page"), Jump("fail_scene")]

        
        textbutton "VOTE: THE GREEN":
            xalign 0.5
            text_color "#000"
            text_hover_color "#00ff00"
            action [Hide("book_page"), Jump("win_scene")]

        textbutton "VOTE: THE random dud":
            xalign 0.5
            text_color "#000"
            text_hover_color "#00ff00"
            action [Hide("book_page"), Jump("win_scene")]


   
    textbutton "CLOSE BOOK":
        align (0.5, 0.9)
        action Hide("book_page")
        text_color "#888"
        text_hover_color "#000"
image jojo = "jojo.png"
define d = Character("you", color="#0000ff")
define j = Character("jojo",color="#ff5100")
define g = Character("green", color = "#59ff00")
define s = Character("Im sorry", color = "#ff0000")

style window:
    
    background Solid("#000000cc") 
    
    
    xfill True 
    
    # Adjust the height of the box
    ysize 300 
    
    
    left_padding 100
    right_padding 100
    top_padding 50

# The game starts here.

label start:
    scene black
    
    show text "The Kwin Died." at truecenter with dissolve
    pause 3.0
    hide text with dissolve

    centered "A society of nesting dolls."
    centered "You're the detective of this world."

    j "Wake up."
    j "Dude, wake up."


    

    scene white with Fade(1.0, 0.5, 1.0) 
    
    pause .5

    with vpunch 
    scene detect with dissolve:
        zoom 2
    
    j "Finally! You’ve been out for an hour. We have a crisis."
    
    
    scene detect with dissolve:
        zoom 1
    show jojo at center with dissolve:
        zoom 3

    j "terible news dud, the kwin died"
    show jojo at left with ease:
        zoom 3
    j "died like last night"
    show jojo at right with ease:
        zoom 3
    j "I went to check on the kwin dud"
    j "shes dead dud"
    j "Im so cool"
    show jojo at center with ease:
        zoom 3

    scene black
    show text "Jojo took us to the kwin" at truecenter with dissolve
    pause 3.0
    hide text with dissolve

    scene hiar:
        zoom 2

    show detective at right with ease:
        zoom 2
    with dissolve



    show jojo at left with ease:
        zoom 3
    with dissolve

    d "woah woah woah"
    d "what the heck happenings here"

    j "this is so bad dud"
    j "termites dud"

    d "Oh boy"
    d "Thats not good"

    hide jojo with moveoutleft

    show detective at center with ease:
        zoom 1.5
    with dissolve
    d "Hmm this is weird"
    show detective at left with ease:
        zoom 2
    d "Termites, in the chmaber of the kwin"
    show detective at center with ease:
        zoom 2
    d "They are never allowed in here because we are clean"
    show detective at right with ease:
        zoom 2
    d "She wouldnt be just allowing termites in here"
    show detective at center with ease:
        zoom 2
    d "This doesnt add up"

    scene black
    show text "You went back to the office" at truecenter with dissolve
    pause 3.0
    hide text with dissolve

    scene detect with dissolve:
        zoom 1.9

    show detective at center with ease:
        zoom 2
    d "THIS IS MURDER!!"
    d "but who"

    show jojo at left with ease:
        zoom 3
    with dissolve
    
    j "lol, if I was the killer I would be so cool"

    d "shut up your not cool"

    show screen detective_hud
    
    # This empty loop keeps the game running forever so the player can click around
    label investigation_loop:
        pause
        jump investigation_loop
    

    return

label jojosiwa:

    scene jomama:
        zoom 1.2
    show jojo at left with ease:
        zoom 3
    show detective at right with ease:
        zoom 2
    j "Hi dud"
    j "Dont mind the stuff dud"
    j "Check on green instead dud"

    with dissolve

    
    jump investigation_loop

label greenin:

    scene dobman:
        zoom 3
    show green at left with ease:
        zoom 3
    show detective at right with ease:
        zoom 2
    g "I HATE THE QUEEN"
    g "I LOVE THE DUST"
    g "MUAHAHAHAHA"

    with dissolve

    jump investigation_loop

label dudman:

    scene chinese:
        zoom 1.2
    show imsorry at left with ease:
        zoom 1
    show detective at right with ease:
        zoom 2
    s "NOO THE QUEEN HAS DIED"
    s "hey detective, I was just making burgers for my dad"
    s "I love the queen"

    with dissolve

    jump investigation_loop

label fail_scene:
    scene hiar
    show detective at center
    d "I knew it! The red lacquer on the drill matched your studio!"
    
    show jojo at right
    j "your right bud! You caught him!"
    
    "YOU WIN - The Kingdom is safe from termites."
    return 

label win_scene:
    scene hiar
    show jojo at center
    j "Dude... what are you talking about? I was with you the whole time."
    
    d "Oh... right. My bad."
    
    "GAME OVER - You accused the wrong doll and the real killer escaped."
    
    menu:
        "Try again?":
            jump investigation_loop
        "Quit":
            return
