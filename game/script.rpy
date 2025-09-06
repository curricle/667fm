# Declare characters used by this game.
define PLAYER = Character(_("YOU:"), color="ffffff")
define OPERATOR = Character(_("OPERATOR:"), color="#FFD26D")
define CALLGIRL = Character(_("CALL GIRL:"), color="#DB6672")
define YOU = Character("[name]", color="#FFD26D")
define THEPHONE = Character(_("THE PHONE:"), color="ffffff")
define MOTHER = Character(_("MOTHER:"), color="#FFD26D")
define THERADIO = Character(_("THE RADIO:"), color="ffffff")

## for easy nvl testing
# define narrator = nvl_narrator
# define menu = nvl_menu
# define PLAYER = Character(_("YOU:"), kind=nvl, color="ffffff")
# define OPERATOR = Character(_("OPERATOR:"), kind=nvl, color="ffffff")
# define CALLGIRL = Character(_("CALL GIRL:"), kind=nvl, color="#DB6672")

# This is a variable that is True if you've compared a VN to a book, and False
# otherwise.
default hasDialed666 = False
default hasDialed777 = False
default hasDialed911 = False
default hasDialed000 = False

#extra numbers
default hasDialed6969 = False
default hasDialed999 = False
default hasDialed420 = False
default hasDialed123 = False

define persistent.completed = False
define persistent.ending911 = False
define persistent.ending666 = False
define persistent.ending777 = False
default game_plus = False

init python:
    def letSoundPlay():
        if renpy.music.is_playing('sound'):
            renpy.pause((10-renpy.music.get_pos('sound')),hard=True)
    
    if persistent.ending666 and persistent.ending777 and persistent.ending911:
        persistent.completed = True
    else:
        persistent.completed = False         

# The game starts here.
label start:

    python:
        name = renpy.input("My name is...")
        name = name.strip() or "you"   

    if persistent.completed and game_plus:
        call gameplus from _call_gameplus
    else:
        call game from _call_game

    return
