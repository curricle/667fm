label game:
# Start by playing some music.
    play music "audio/bensound_tomorrow.mp3"

    scene bg phonebox medium
    with fade

    "you've heard the rumors. everyone has. especially around these parts." 

    "it's a dreary old city with little to show for except its deteriorating skyscrapers, jutting into a dark horizon. it's funny, to think about them, as this awful show of human desire." 

    "human desperation for something more incredible than the backlit mountains in the distance, always there, always watching, with their acres of trees and sinking fog."

    nvl clear

    "so yes. you've heard the rumors. you've chased them down like a bad high. a good one." 

    RADIO "now playing, la vie en rose. tonight, on 66.7fm. thank you for your continued patronage."

    "the noise jolts you awake."

    "there’s nothing in sight that would make that sort of announcement."

    "maybe it’s the nerves."

    "the sky threatens to open up and swallow you whole. there’s no use delaying the inevitable." 

    "you focus your gaze on the subject of your journey."  

    "your fingers press against the phone box, hover over the glass and the worn down steel." 

    "the dingy phone booth has been left for dead by government officials and local populace alike." 

    "it isn't chic enough to be considered a hipster haunt, nor is it broken enough to be considered a public nuisance."

    nvl clear
    
    "you bite down on any hesitation you have left. there isn't much of it, anyways. otherwise, you wouldn't be here."

    "you'd be home, getting ready for another miserable day tomorrow, another maybe, sort of, kind of sludge day. another ride to the office, squished between two humans with better things to do, clutching at the safety bar of the subway car. you'd be apologizing, bent at the waist, bowing so deep and so exaggerated, for the latest tragedy in your department."

    nvl clear

    "so maybe it was fine. that you weren't there."

    "you were here." 

    "you were here in the moment, gloved hand feeling for the metal handle. you don't dare look with your eyes. your gaze is trained on the inside, past the glass and the sleet and the unforgiving fluorescents."

    "there's a card. you have a copy pressed against your chest, in between sheer blouse and overpriced jacket."

    nvl clear

    "you grip the handle. give it a shake. the hinges squeak. move forward. one step at a time. the point of no return."

    "the phone booth is cramped and claustrophobic. the walls are glass and metal, sure, but the rows of cards, all brilliant and dazzling, with rows of teeth and perfectly disheveled lingerie, it's the great wall."

    nvl clear
    
    PLAYER "you'd think they'd put a better light in here."

    "your own voice surprises you. it's almost a little too clear."

    "you're half expecting it to be muffled by the behemoth of girls on film, but they do no such thing."

    "it's like they're waiting for you."

    "this was stupid. this was a stupid idea but the phone, its dark receiver and stainless steel base, it beckons."

    "you close the door behind you."

    "if you thought your voice was loud earlier..." 

    nvl clear

    PLAYER "christ."

    "you press your back against the wall you have created. you stare at the phone."

    menu:

        "the card burns against your skin. your fingers reach forward. you want to cradle the phone against your chest, examine every groove and ridge." 

        "should you?":
            jump should

        "you abstain.":
            jump abstain

    label should:
        "you shouldn't think about stuff like that. it's a phone."

        "it's a phone, and it's in your hand, you press it against your ear and shoulder, finding a good spot for it."

        jump afterShouldAbstain


    label abstain:
        "it's probably very unhygienic. the fact you're touching it with gloves on is enough to make you feel more normal about it. the receiver finds a place against your shoulder, somewhere in the ridge where it hovers against your ear when you tilt your head." 

    label afterShouldAbstain:

        nvl clear
        
        "shit. do you even remember the phone number?"

        "getting all worked up like this, only to forget the most important part."

        show numpad with dissolve

        "the dial pad sings. its cool metal buttons, an orchestra. each button an instrument, ready to play."

        

    label dial:    

        $ renpy.music.set_pause(False, channel="music")

        show numpad with dissolve

        menu:

            PLAYER "it must've been..."

            "666.":
                jump dial666

            "777.":
                jump dial777

            "911.":
                jump dial911

            "123." if not hasDialed123:
                jump dial123

            "999." if not hasDialed999:
                jump dial999

            "6969." if not hasDialed6969:
                jump dial6969

            "420." if not hasDialed420:
                jump dial420

    label dial666:
  
        play sound "666.ogg"
        queue sound "ring-pickup.ogg"

        "you press down on the dialpad, 6-6-6." 
        "the phone hums. the dial tone is familiar." 
        
        hide numpad with dissolve 

        stop music
        play music "audio/bensound_ofeliasdream.mp3"


        CALLGIRL "hello?"
        PLAYER "hey."
        CALLGIRL "haha."
        CALLGIRL "hey is one way to open."
        "her voice is a piece of silk chiffon, brushing against your throat."
        "you hold onto the receiver. without missing a beat, you lean back against one of the four walls."
        PLAYER "you're the one who answered with hello."
        PLAYER "a little tame for a girl of your sort, right." 
        PLAYER "so... i'm thinking. we can talk for a bit."
        CALLGIRL "talk, huh?"
        "she's humoring you. you don't even know why you said that."
        "talk to an escort?"
        "the only thing you need to talk about is where to meet."
        "her card stares at you from behind the phone."
        "6-6-6 – i promise to never let you go." 
        "the other girls snicker at your expense."
        CALLGIRL "i've bed my share of idiots, but they all understood that this is work, y'know."
        CALLGIRL "so let's get to it."
        "you can feel her drag her nails down your back. she'd find a way under your layers." 
        "she'd pick them apart, one by one." 
        "first, your jacket. she'd note the brand."
        CALLGIRL "office worker, huh?"
        PLAYER "a corporate slave no longer." 
        PLAYER "it was my last day today."
        "second, your blouse. she'd brush her fingers against the material and comment on its quality."
        CALLGIRL "oh?" 
        CALLGIRL "i suppose that makes sense."
        CALLGIRL "if you're talking to me, and all."
        PLAYER "yeah."
        PLAYER "i guess."
        PLAYER "although... even if i wasn't calling you. it'd be my last day."
        CALLGIRL "hmm."
        CALLGIRL "i guess i'm a little sad about it."
        CALLGIRL "i know i'm the last option, but..." 
        "she sighs so prettily."
        "last option, huh."
        "for a girl in her line of business... being the last option was almost a great honor." 
        CALLGIRL "but i do take my work seriously. if you're serious about it."
        PLAYER "i don't know how seriously you can take this sort of thing."
        "you twirl the phone cord around your index finger." 
        "third. the card."
        CALLGIRL "you wound me."
        CALLGIRL "let's talk, then."
        CALLGIRL "tell me about yourself."
        PLAYER "what is there to tell."
        CALLGIRL "well, you used to be an office worker."
        CALLGIRL "what kinda stuff did you do?"
        PLAYER "fraud, embezzlement. the works."
        CALLGIRL "i meant your actual workplace responsibilities, but that makes sense, too."
        CALLGIRL "did you get caught?"
        "you did. but you also made it obvious. i mean."
        "who really gave a shit about how much money you were taking."
        "they were more mad that someone broke the rules."
        "and maybe the girl who turned you in, she was more mad that you didn't cut her a better deal."
        "and maybe, the security officer who covered for you, and lost everything?"
        "maybe she's happy to cash in on her threat."
        "to be honest..."
        PLAYER "it wasn't that big of a deal."
        CALLGIRL "right. of course."
        CALLGIRL "god, maybe you got fired because you're so dry."
        CALLGIRL "do you talk to your clients like this, too?"
        PLAYER "haha. i wasn't on the phones for a reason."
        PLAYER "but it's nice, to be on them for a change."
        PLAYER "it's weird."
        PLAYER "i think it's weird that i'm not as nervous anymore."
        CALLGIRL "now that's the real issue."
        "her laughter is soft. just enough for you to hear, to cling to. i made her laugh, you think, in a twisted way, it makes you so happy."
        "maybe not happy."
        "maybe it's something else entirely."
        "the two of you don't know each other, after all."
        "the kindness of a stranger with the ultimate death wish? hmm."
        "is that what you have?"
        "a death wish?"
        CALLGIRL "so. you ruined someone's life."
        CALLGIRL "give or take?"
        PLAYER "if you can summarize it so neatly, then i suppose it must be true."
        CALLGIRL "the story you tell, it belongs to you alone."
        CALLGIRL "i'm your devoted listener."
        CALLGIRL "your beloved radio host."
        PLAYER "haha. as if."
        PLAYER "i heard an ad for a radio show tonight."
        PLAYER "66.7fm. i thought it was funny."
        PLAYER "how lucky do you have to be to miss 66.6."
        CALLGIRL "or unlucky? maybe it was fate."
        CALLGIRL "if you can believe in something so fickle."
        PLAYER "you don't seem the type."
        "you can see her so clearly. leaning over an old school rotary phone. you can see her negligee slip off her shoulder. her fur coat doesn't offer any sort of reprieve."
        "you can see her smile."
        "it's sharp toothed and victorious." 
        CALLGIRL "oh, darling. i'm whatever you can pay for, you know."
        CALLGIRL "if you want me to believe in the mundane, i can."
        "she leans forward, you hear her breath hitch."
        CALLGIRL "i can make any of your dreams come true."
        "it sounds stupid when you think it, sounds worse when she says it."
        "because she makes it sound like it can actually happen."
        "what about oblivion, my lady?"
        CALLGIRL "all you need to do is say the word."
        CALLGIRL "that's why you called, right?"
        "you want to say something to the contrary."
        "like, no, i called because you're an urban legend."
        "no, i called because i wanted to get laid."
        "no, i called because i was a coward."
        CALLGIRL "so?"
        PLAYER "then let's meet."
        PLAYER "come with me."
        CALLGIRL "then i will walk with you. i promise to not let you go alone."
        "the line goes dead."

        scene bg subwaye
        with fade

        "you are waiting for a train that will never come."
        "the station is cold and empty. a nondescript bench colors your vision. the lights flicker in, and out." 
        "you wonder if this is the sort of station that your accomplices faced."
        "boxes in hand, severance pay in their bank accounts."
        "something like, a liability and threat to litigate." 
        "how did you feel when you got home to your empty apartment?"
        "dead goldfish overturned on the living room floor."
        "how did you feel when you found the card."
        "a girl to die for – 666."
        "how did you feel when you decided this was the only way out?"
        PLAYER "i wanted to bring someone down with me."
        "further and further, you will walk."

        scene bg black
        with fade

        "she isn't coming."

        $ persistent.ending666 = True
        
        return

    label dial777:

        play sound "777.ogg"
        queue sound "ring-pickup.ogg"

        "you press down on the dialpad, 7-7-7."
        "the phone scoffs. the dial tone is cold." 

        hide numpad with dissolve

        play music "halloween_angel.mp3"

        CALLGIRL "hello?"
        "you bite down on your lower lip."
        "this was supposed to be a joke."
        "some well thought out prank."
        "this wasn't supposed go anywhere."
        CALLGIRL "heeeello?"
        CALLGIRL "and you're a mouthbreather, too."
        CALLGIRL "pleasant."
        PLAYER "i am not."
        CALLGIRL "that's where you draw the line?" 
        PLAYER "unfortunately, no."
        PLAYER "i wish it were."
        PLAYER "it would have saved me a lot of grief."
        CALLGIRL "oh?"
        "her voice is a caramel apple. it's molasses. it's smooth and it is thick and it threatens to suffocate." 
        "you used to have these at the fair. a carnival? it was a long time ago."
        "your mother would tell you they were bad for you and that you shouldn't bother wasting your money on it."
        "but they looked so good."
        "just a bite wouldn't hurt, right?" 
        PLAYER "so."
        PLAYER "how do you work?"
        "better see it through, then."
        "wouldn't be the biggest waste of time in your life." 
        CALLGIRL "you have my card, right?"
        PLAYER "yes. i do."
        PLAYER "it's in my shirt."
        PLAYER "i couldn't remember the number."
        PLAYER "i'm glad you picked up."
        "you aren't. you are furious with yourself." 
        CALLGIRL "hmm, i see."
        CALLGIRL "then, i am glad too."
        CALLGIRL "it would have been bad if someone else answered your call, right?"
        PLAYER "right."
        "it would not have mattered."
        "well."
        "maybe it would have."
        "if it was anyone else, would you have already hung up?" 
        CALLGIRL "then. tell me."
        CALLGIRL "what are you looking for, tonight?"
        PLAYER "someone to talk to?"
        CALLGIRL "i'm a little expensive for a therapist, you know?"
        "you can see her, legs crossed at the knee. leaning against her recliner. she surely has something that gives way at her whim."
        "her fur coat shifts with every elegant laugh."
        PLAYER "do you like torturing your clients."
        CALLGIRL "torture!" 
        "she says it like it's the most remote thing in the world. torture, her?"
        "as if she could be capable of such a thing!" 
        CALLGIRL "my entire line of business is about pleasure, dear."
        CALLGIRL "i pride myself on granting wishes."
        CALLGIRL "i'm sure someone like you can think of something they want more than anything in the whole entire world right?"
        PLAYER "is sex really such an incredible way to grant a wish?" 
        CALLGIRL "you know that isn't my forte."
        CALLGIRL "it is something i do, but that's not what this line is for."
        "she pauses. almost like she remembered something mid rant. she doesn't like your assessment."
        CALLGIRL "how old are you?"
        PLAYER "i'm old enough."
        CALLGIRL "fair."
        PLAYER "i don't need a wellness check, if you're so worried."
        CALLGIRL "hah. i've had to walk worse to the end of the call."
        PLAYER "it almost sounds like you're shepherding them."
        CALLGIRL "call me jesus christ, god all mighty."
        PLAYER "he's the son of god. he wouldn't take a title like that."
        CALLGIRL "i didn't realize i was talking to an altar boy."
        PLAYER "that was a long time ago."
        "it was a long time ago."
        "you can't remember the last time you stepped into a church, let alone taken the eucharist."
        "it's sacrilegious, being so detached from the word of god."
        "your mother made such a terrible face when you told her you wouldn't be attending sunday worship anymore."
        "she said something that sounded horrible at the time, but as the years have gone by, you find yourself agreeing with her more." 
        MOTHER "i wish you well on your journey. but know that you will walk it alone." 
        CALLGIRL "then, what kind of person are you now?"
        "that's hard to say."
        "what kind of person were you?" 
        "you worked in an office, but you were an assistant for the first floor receptionist."
        "you recently got promoted from 'no one would notice if you left early' to 'if you left early, you'd get reprimanded'."
        "which is good, you think."
        "it means you've become useful, in some way."
        "maybe the upper echelon has decided that the way you swipe identification cards for visitors is unbelievably perfect and wonderful."
        PLAYER "a boring person."
        CALLGIRL "is that what we call good people now?"
        PLAYER "goodness has nothing to do with excitement, i fear." 
        CALLGIRL "but isn't it a little exciting to do something dangerous?"
        CALLGIRL "to be a little bad?"
        PLAYER "no."
        "no. it isn't."
        "when was the last time you did something that genuinely thrilled you?" 
        PLAYER "this is probably. the most insane thing i've done in a long time."
        CALLGIRL "haha. is that so?"
        CALLGIRL "then,  i'm honored to be your escort for the evening." 
        "you scoff. you don't realize the sound's left your mouth until the call girl laughs."
        "an honest laugh. something that could melt snow."
        "god."
        "he must be real. if this woman is bringing you to your knees."
        "you could build an altar of worship here."
        "every card asks to be prayed to. prayed for."
        "preyed on."
        "your heart skips a beat. you can hear her lick her lips."
        CALLGIRL "what sort of promise do you want to make with me?"
        PLAYER "the sort that makes it all go away."
        "aren't good people supposed to be rewarded for their piety?"

        scene bg lakepath
        with dissolve

        play music "halloween_end.mp3"

        "you wonder."
        "was this how god intended the end?"
        "you make your way through the outskirts of the city." 
        "you walk past your usual station, you walk past your childhood home." 
        "you can't look back."
        "if you do. you're scared. you're scared you'll see your mother."
        "in her sunday best. waiting for you to come back home."
        "you finally reach the end of your journey."
        "the dark night and the bright moon. the mountains cut her in half."
        "the dense fog seeps into your clothes."
        "you take a step forward."
        "surely there was a better way? an easier way?"
        "you can hear her voice."
        CALLGIRL "would you have been satisfied with that?"
        "no, you wouldn't have."
        CALLGIRL "or would you rather…end it all with me?"
        CALLGIRL "we can go together."

        #transform bg lakepath:
        #    zoom 1.0
        #    ease 1 zoom 2.0
        scene black
        with dissolve

        "she isn't coming."

        $ persistent.ending777 = True
 
        
        return
        

    label dial911:

        play sound "911.ogg"
        queue sound "ring-pickup.ogg"

        "you press the numbers 911 before you can lose your nerve."  

        "you wait as the call rings."

        "someone picks up on the other side of the line."

        play music "sadness.mp3"

        hide numpad with dissolve

        OPERATOR "911. what's your emergency?"
        "you're almost one hundred percent sure that operators shouldn't abbreviate their words."
        OPERATOR "hellllo?"
        "or be so carefree. but it's too late to hang up."
        "the operator laughs, her tone light and lovely."
        OPERATOR "cold feet, huh?"
        OPERATOR "we get calls from this line every so often."
        OPERATOR "it's always interesting to see what kind of person is on the other line."
        "what kind of person are you, you have to wonder."
        "it's not like you've given her a lot to work with."
        "just a misplaced call by an idiot."
        "you forget how to speak."
        "the operator doesn't mind."
        "maybe she's used to it."
        OPERATOR "sometimes you just need someone to talk to."
        OPERATOR "and our side of the office doesn't really get a ton of people."
        OPERATOR "real or perceived emergency."
        OPERATOR "we're usually doing clean up for what happens there."
        OPERATOR "so i'm really happy."
        OPERATOR "that i got to talk to you today."
        OPERATOR "go home, all right?"
        OPERATOR "i'm sure it's cold out there tonight."
        OPERATOR "do you need someone to come get you?"
        "you're shaking your head, but that's not a visual cue she has."
        "you can't think of something more shameful. aside from everything else you've considered today."
        "but the idea of someone finding you, in your current state."
        "it makes you want to crawl back into the sewer you came from."
        PLAYER "no. that's fine. thank you."
        PLAYER "sorry."
        PLAYER "uh."
        PLAYER "i didn't mean to call. you."
        OPERATOR "oh."
        "you can't tell what that means."
        "was she sad? was she happy?"
        "you weren't ever good at that sort of stuff anyway."
        "that's what put you in this situation in the first place."
        OPERATOR "well, that's too bad."
        OPERATOR "i'm glad you did, though!"
        OPERATOR "are you sure, you don't need any help?"
        OPERATOR "my shift ends soon. i can stop by."
        PLAYER "no."
        PLAYER "i'll get home."
        OPERATOR "all right."
        "you start to disengage. the phone receiver is on its way out."
        OPERATOR "wait."
        "you wonder if she gets paid by the word."
        PLAYER "yeah?"
        OPERATOR "goodnight."
        PLAYER "right."
        PLAYER "goodnight."

        OPERATOR "get home safe."
        OPERATOR "you don’t need to feel like you have to be brave. y’know."
        PLAYER "this is honestly getting really weird so i’m gonna let you go."
        "you hang up before she can say anything else."
        "but."
        "you can almost hear her, pressed against your ear."
        OPERATOR "what does the other side look like, i wonder."
        "you leave the phone booth."
        "no one is coming." 


        $ persistent.ending911 = True

        return


    label dial123:

        $ hasDialed123 = True

        $ renpy.music.set_pause(True, channel="music")
        play sound "123.ogg"
        queue sound "ring-pickup.ogg"

        "you press down on the dial pad, 1-2-3." 
        "the phone rings."

        hide numpad with dissolve 

        play music "audio/vintage-upbeat.mp3"

        THEPHONE "ABC, it's easy as 123"
        THEPHONE "as simple as ██████, ABC, 123"
        THEPHONE "baby, you and ██ girl."
        "the line goes dead."

        play music "audio/bensound_tomorrow.mp3"
        $ renpy.music.set_pause(True, channel="music")

        jump dial

    label dial999:

        $ hasDialed999 = True
        $ renpy.music.set_pause(True, channel="music")
        play sound "999.ogg"
        queue sound "ring-pickup.ogg"

        "you press down on the dial pad, 9-9-9." 
        "the phone rings."

        hide numpad with dissolve 
        
        play music "audio/bensound_enigmatic.mp3"

        THEPHONE "wadda ya mean? isn't it just, like abstract, or something like that?"
        THEPHONE "it's just black and white scribbles. there's no meaning there. that's it."
        THEPHONE "what about you, ██████? does it look like anything to you?"
        THEPHONE "hmm. i guess it looks like... a ██████████?"
        THEPHONE "see...? i mean this totally looks like one... here, and here..."
        THEPHONE "what the hell is a ██████████?" 
        "the line goes dead."

        play music "audio/bensound_tomorrow.mp3"
        $ renpy.music.set_pause(True, channel="music")

        jump dial

    label dial6969:


        $ hasDialed6969 = True
        $ renpy.music.set_pause(True, channel="music")

        play sound "6969.ogg"
        queue sound "ring-pickup.ogg"
        
        "you press down on the dial pad, 6-9-6-9." 
        "the phone rings."

        hide numpad with dissolve 
        
        play music "audio/bensound_allthat.mp3"

        THEPHONE "██████ in this house"
        THEPHONE "there's some ██████ in this house"
        THEPHONE "there's some ██████ in this house"
        THEPHONE "there's some ██████ in this house (hol' up)"
        THEPHONE "i said certified █████, seven days a week"
        THEPHONE "█████████████, make that ██████ game weak, woo"
        "the line goes dead."

        play music "audio/bensound_tomorrow.mp3"
        $ renpy.music.set_pause(True, channel="music")
        jump dial

    label dial420:

        $ hasDialed420 = True 

        play sound "6969.ogg"
        queue sound "ring-pickup.ogg"

        "you press down on the dial pad, 4-2-0." 
        "the phone rings."

        hide numpad with dissolve 

        play music "audio/bensound_perception.mp3"

        THEPHONE "a place like no other. a global research university, ██ santa cruz is part of the world's most celebrated system of ██████ higher education, and stands among the leading institutions of higher learning."
        THEPHONE "the campus rests among redwood forests on former ranchlands above the city of santa cruz and the ███████ ocean—both of which provide opportunities for ████████████████████ recreation."
        THEPHONE "we invite you to find your voice at █████████████ █████████████ ████████████ █████████████████████ ██████████████████ █████████."
        "the line goes dead."

        play music "audio/bensound_tomorrow.mp3"
        $ renpy.music.set_pause(True, channel="music")

        jump dial


return