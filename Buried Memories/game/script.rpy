# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define u = Character('???', color="#673ab7")
define i = Character('Icarus', color="#673ab7")
default availableroutes = ["good","bad","neutral","true"]
default items = []
define fastfade = Fade(0.3, 0.0, 0.3, color="#000") 
default currentroute = "neutral"
default drawer_visited = False
default paintingdestroyed = False
# The game starts here.

label start:
    

    u "..."
    u "So, you found it."
    u "Even after everything between us, you still were too stubborn to let go."
    u "...fine."
    u "The truth is in your hands. Now...well, now it's your job to find it." 
    u "But this will contain some dark stuff. Are you sure you're ready?"

    menu:
        "Yes":
            jump yes
        
        "No":
            jump no
    
label yes:
    u "..."
    u "You aren't who I thought you were."
    u "But no matter."
    u "I see I didn't give you enough credit."
    u "You've picked your poison. Don't blame me for what you find."
    pause 1
    jump beginning

label beginning:
    play music "audio/mainbgm.mp3" volume 0.25
    scene icarusbedroom
    with fastfade
    i "..."
    pause 1.0
    i "I think about it every day. The look of fear."
    i "But...at least I moved away. I never have to look at it again."
    jump bedroom

label bedroom:
    if paintingdestroyed == False:
        menu:
            "Go to hallway":
                jump hallway
            "Inspect the painting":
                jump painting
            "Check the desk":
                jump desk
    if paintingdestroyed == True:
        menu:
            "Go to hallway":
                jump hallway
            "Check the desk":
                jump desk

label painting:
    scene oceanpainting
    with fastfade
    i "A top-down painting of a beach."
    i "..."
    i "Why did I even keep this?"
    if "knife" not in items:
        scene icarusbedroom
        with fastfade
        jump bedroom
    if "knife" in items:
        menu:
            "Go back":
                scene icarusbedroom
                with fastfade
                jump bedroom
            "Destroy it":
                $ availableroutes.remove("neutral")
                $ availableroutes.remove("good")
                $ paintingdestroyed = True
                scene black
                with fastfade
                play sound "audio/paper-ripping.mp3"
                i "I use the knife to destroy the painting."
                scene oceanpaintingripped
                with fastfade
                i "..."
                i "Serves her right."
                scene icarusbedroom
                with fastfade
                jump bedroom



label desk:
    scene bedroomdesk1
    with fastfade
    i "My desk."
    i "My computer is still on."
    if drawer_visited == False:
        menu:
            "Check the drawer":
                jump drawer
            "Go back":
                scene icarusbedroom
                with fastfade
                jump bedroom
    if drawer_visited == True:
        menu:
            "Go back":
                scene icarusbedroom
                with fastfade
                jump bedroom

label drawer:
    $ drawer_visited = True
    if "knife" not in items:
        scene opendrawerwithknife
        with fastfade
        i "..."
        menu:
            "Take the knife":
                jump knifeobtained
            "Read the note":
                jump note1
            "Leave it":
                jump desk
    if "knife" in items:
        scene opendrawernoknife
        with fastfade
        menu:
            "Read the note":
                jump note1
            "Go back":
                jump desk

label knifeobtained:
    $ items.append("knife")
    scene opendrawernoknife
    with fastfade
    i "..."
    jump drawer

label no:
    u "..."
    u "As I thought. You're afraid of what you may find."
    u "And I don't blame you."
    pause 3
    u "..."
    u "y o u ' r e s t i l l h e r e ?"
    u "G E T O U T."
    $ renpy.quit()

return
