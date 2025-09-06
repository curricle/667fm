label gameplus:

    scene bg phonebox medium
    play music "audio/Dark Romance Piano.wav"

    "the phone booth's been condemned." 
    "it's not as exciting of a victory as you hoped, but after the last string of incidents…"
    "the city finally had to do something about it."
    "too many people were talking about it online." 
    "it wasn't something they wanted to get worse." 
    "or... something like that."

    menu:
        " "

        "press ahead.":
            jump ahead

        "reminisce.":
            jump reminisce

    label ahead:
        "you press ahead. there's not a lot to think about tonight."
        "your white coat does nothing to protect you from winter's chill."
        "you shrug it off, shoulders peeking to meet it head on."
        "after all, this was the final night."
        "one, two, three. each step is measured and precise." 
        "you keep a proper distance, careful not to draw attention to yourself."
        jump cardoutmenu

    label reminisce:
        "this is not the first time you've made this trip." 
        "the phone booth is a bit of a legend on your side of the world."
        "stories circulated around emergency rooms in the area, about a woman with a promise."
        "a woman who you could only call at three a.m."
        "ghost stories like this do not scare you."
        "you have seen worse in daylight."
        "and yet..."

        "there's something about tonight that puts you on edge." 
        "the phone booth is here."
        "you stop. the light posts flicker." 
        "it's just you and her. you can imagine her. draped over a table, long legs tangled in a lace dress."
        "she's dressed in a funeral shroud, layers of velvet and sateen." 
        "her lips are painted black."
        jump cardoutmenu

    label cardoutmenu:
        menu:
            " "
            "take the card out.":
                jump cardout

    label cardout:
        "XXX-XXX-X000"
        "IN SICKNESS AND IN HEALTH"
        "the letters are all individually cut. scrap pieces from magazines and newspaper." 
        "you bring the card to your lips."
        "it smells like your perfume."

        "you open the door to the phone booth. the calling cards fall with ease, rustled by the movement." 
        "the phone is beautiful. its vinyl is peeled and its surface is scratched beyond repair." 
        "you know what you must do."

        show numpad with dissolve 

        "you dial the number."

        menu:
            " "
            "000.":
                jump dial000

    label dial000:
        play sound "000.ogg"
        queue sound "ring-pickup.ogg"
        "you press down on the dial pad, 0-0-0." 
        "the phone smiles. the dial tone is sharp."
        hide numpad with dissolve 
        CALLGIRL "hello?"
        YOU "hey."
        YOU "it's been a while."
        "your escort laughs."
        "that laugh, for a weaker person, would have turned their blood into ice."
        "for you?"
        "it is the laughter of an old friend."
        CALLGIRL "to think you would be my final caller."
        CALLGIRL "it's a little pathetic, crawling back to me like this."
        CALLGIRL "so. what can i do for you?"
        YOU "i have some questions for you."
        CALLGIRL "did you swap jobs at some point?"
        "she is ire and gritted teeth." 
        CALLGIRL "because last time i remember talking to you was in a hospital waiting room."
        YOU "i still work as a dispatcher."
        CALLGIRL "then hang up the call."
        "both of you sigh."
        CALLGIRL "i'm serious."
        YOU "i talked to one of yours last week."
        YOU "they must've misdialed. i'm glad they did."
        CALLGIRL "that's a shame. i want to meet all of my callers."
        CALLGIRL "it's part of the job."
        YOU "is that why you leave them at the end?"
        YOU "is that why you leave them to die?"
        "you can hear your escort click her tongue."
        "you forget yourself."
        "this is her line. this is her domain."
        YOU "in sickness and in health, huh."
        CALLGIRL "did you not like it?"
        CALLGIRL "the idea? of us?" 
        YOU "you're such a bitch."
        CALLGIRL "aww."
        CALLGIRL "i'm sorry. maybe you're so mad because you wanted me all to yourself."
        YOU "that is not the case."
        CALLGIRL "then?"
        CALLGIRL "do you think yourself the better person?"
        CALLGIRL "because you're in the light, and i'm in the dark?"
        YOU "that's – not what this is about."
        CALLGIRL "then tell me. cut through me. i want to see how deep you can dig the knife."
        CALLGIRL "do we not both provide a beautiful dream to those who call us?" 
        YOU "that's not true."
        YOU "what you offer is twisted."
        YOU "and it isn't fair to those who still have a chance to be saved."
        CALLGIRL "that's such a sweet assessment."
        CALLGIRL "so idealistic."
        CALLGIRL "so dramatic."
        CALLGIRL "then."
        CALLGIRL "if it isn't about us."
        CALLGIRL "should i come over? come down from my evil lair?" 

        menu: 
            " "
            "yes.":
                jump yes
            "no.":
                jump no

    label yes:
        "you're as much of an idiot as she thinks you are."
        "your voice catches in your throat."
        "you will not say it."
        "you clutch the phone against your chest. you're sure that she can hear your heart."
        YOU "you're a nightmare people can't wake up from."
        CALLGIRL "that's right."
        CALLGIRL "can i offer you some reprieve?" 
        CALLGIRL "maybe i've just been waiting for you to call me."
        jump waiting

    label no:
        "as if she could afford such an extravagant home in this economy."
        "an evil lair. probably a studio apartment up the hill."
        "you've been to her old house."
        "it used to be your house, too."
        "you want to tell her. there's no need for any of this."
        "you just wanted her to tell you the truth."
        "maybe the answer would be too much for you."
        "what if there wasn't a reason for any of it?"
        "she's always been like this."
        "acting on a whim."
        "you know your devil. she sings you to sleep."
        CALLGIRL "can i offer you some reprieve?" 
        CALLGIRL "maybe i've just been waiting for you to call me."
        jump waiting

    label waiting:
        "she hasn't."
        "but there's a part of you who thinks – the two of you, walking hand in hand towards a great unknown."
        "it wouldn't have been so remote of an idea."
        YOU "come see me, then."
        CALLGIRL "do you want me to wear red?"
        CALLGIRL "or blue?"
        YOU "i know you only wear black."
        CALLGIRL "then you do not know me that well."
        CALLGIRL "red it is."
        CALLGIRL "wait for me there."
        YOU "i won't."
        "you won't." 

        #[[BG ZOOM OUT]]
        scene bg alley with dissolve
        play music "lost_nowhere.mp3"

        "you do."
        "you wait for her."
        "maybe you are stupid to do so."
        "but you need to see her. you need to talk to her."
        "you need to tell her she's wrong, and that you're right?"
        CALLGIRL "my oh so magnanimous caller." 
        CALLGIRL "are you ready to pay your due?" 
        "but you don't wait long enough."
        "the two of you have always been two ships passing in the night." 
        "maybe she is the yacht and you are the broken lighthouse."
        "you hope she crashes."

        scene bg gasstation
        play music "Red Roses.wav" fadein 1.0

        YOU "i wonder if i'll ever be able to afford you."
        "you settle back into the comfort of the driver's seat."
        "the radio plays a staticy rendition of la vie en rose."
        THERADIO "alors je sens en moi, mon cœur qui bat."
        "the road is long. it is quiet. it aches." 
        "but you can see her at the end of the line."

        #[[BG ZOOM – DARKNESS]]
        scene black with dissolve
        #[[IF U HAVE THE CALLGIRL SHADOWED CG THIS WOULD BE IT]]

        play music "lost_nowhere.mp3"

        CALLGIRL "in the end, aren't we the same?"
        CALLGIRL "offering people a moment of respite?"
        CALLGIRL "i'm willing to do the same for you."
        CALLGIRL "goodnight." 


    return