from txtai.embeddings import Embeddings
from transformers import pipeline

# create embedding + QA

embeddings = Embeddings({
    "method": "sentence-transformers",
    "path": "sentence-transformers/all-MiniLM-L6-v2"
})

qa = pipeline("question-answering", model="distilbert-base-cased-distilled-squad")


#knowledge base lyrics
lyrics = [
    """Song Title: Visit from the past

Pre-chorus:
Remember all the promises we made//
Remember all the dreams that we chased//
Am I a part of you or just parted you from you?//
But nonetheless I know, I ain't want to be you//

Chorus:
Wonder where we'd be if you kept all our dreams and promises//
When ya reminiscing, tell me, are you proud of me?//
Am I just a slipping thought in your anamnesis?//
I wonder where we'd be if ya kept all our dreams and you weren't my antithese//

Verse 1:

When looking at the man in the mirror, are you liking your reflection when reflecting on me//(1.5)
I've been purposely perusing through your verses and I'm seeing that most are 'bout me//(1.5)
Never liking my image ya putting a lot of filters on me//(.5)
[3.5]

Cropping and cutting the pictures that are painted inside of your frame of mind//(1.5)
When losing all the pieces that were present, tell me do you get a peace of mind?//(1.5)
I just hope you suffer more and more when you purge a piece of mine//(1.)
[4]

The glass house broke, I'm sitting here and looking at the shards//(1)
Of broken promises and broken hearts//(.5)
You wanna run away from me but don't know where to drive//(1.)
When so closed off, do you have an open mind?//(.5)
You looked away from me, now tell me, do you have an open eye?//(1)
[4]

I am  sorry if I ask a lot, but you have left me with a lot of open questions//(1)
but a lot of closed doors and no compassion//(.5)
I looked to you as a better me and a companion//(.5)
That was facts, but now I'm feeling like just an opinion//(.5)
I'm buried in oblivion//I bleed for you vermillion// (.5)
But now you're yellow and what a change in pigment//(.5)
[3.5]
And as long there's a part of me in you, I'll always say...

Pre-chorus:
Remember all the promises we made//
Remember all the dreams that we chased//
Am I a part of you or just parted you from you?//
But nonetheless I know, I ain't want to be you//

Chorus:
Wonder where you'd be if you kept all my dreams and promises//
When ya reminiscing, do you think I'm proud of me?//
Am I just a slipping thought in your anamnesis?//
I wonder where you'd be if ya kept all our dreams and you weren't my antithese//

Verse two:
First off, I just want to say thank you for visiting//(1)
I'll respond to what I can from the critique you have given me//(1)
I know ya mad, but bear with me//(.5)
I don't need your sympathy, I want your empathy//(1)
Sartre said, “Man is not something that is, but something that is to be.”//(2)
I'm not what you think I should have been// But I'm what you couldn't be//(2)
Ya caught up in the illusion of continuity//(.5)
[8]

When the glasshouse shattered, I pieced myself together with a heart of gold—kintsugi//(2)
Had a lot of peers in the past that I'd kill to be//(1)
But now I am becoming me by learning to be me because I'm keen to be//(2)
Time flows, and now I know you don't step in the same river twice//(1)
You are you and I'm I, but who's next after us?//(1)
You don't know and I don't know, but that is  fine//(1)
[8]

Pre-chorus:
Remember all the promises we made//
Remember all the dreams that we chased//
I am still a part of you, though I parted from you//
I want nothing less than better than you//

Chorus:
Wonder where you'd be if you kept all my dreams and promises//
When I'm reminiscing, I do think I'm proud of me//
You are not a thought, just a slipping through in my anamnesis//
I wonder where I'd be if I kept all our dreams and you weren't my antithese//

Verse 3:
[Older self]
Lost some pieces of you in fugue state//
Don't know what to do with new space//
So my brain resorts to confabulation//
I can't say I know you, but just know this is not the destination//

[Younger self]
I don't want to be holding you back//
I just want to be holding your back//
I had a grudge, now I am letting it pass//
I am a piece from your past, and I hope I'll give peace from your past//

Pre-chorus:
Remember all the promises we made//
Remember all the dreams that we chased//
You're still a part of me, though I parted from you//
I want nothing less but better for you//

Chorus:
Wonder where we’d be if we kept all our dreams and promises.
Now I’m reminiscing and I think I’m proud of me.
You’re not a thought—you’re the gold in my kintsugi.
I wonder where we’d be if we kept all our dreams and weren’t antithese//

""",
"""
change is constant and in its presence I be showing animated adaptation//
a man of thought, impatience with the actions, my affirmations are attested//
the beast unleashed, I bit the leash, I didn't wanna be the dog in dogma, made assessments then assertions//
In every breath I air you hear the passion, it is aspirated aspiration//
Up in the lab with the pen and pad as apparatuses, experimental with alliterations//
My skill transcending artificially generated  lyrical amalgamation// 
got acquaintances who having ambivalent admirations//
some where closest but we had falling out because of alienation of affection//
Now I am viewed as an aggravating aberration// (fascinating!🤣)
what a paradoxical position, I am amused and apathetic//
"live and learn's the mindset, live to learn it the mission" forms the basis of my living, 
I am Bayesian in my thinking, 
if space can band and time can loop do not anticipate a straightened line through your existence, singular linearity is ossified and antiquated//

or maybe this is a hasty generalization and I still gotta deal with my atavistic ignorance//
I see the world around me and I wonder about it's mechanistic elegance//
And as to why we here I find a lot of inconsistence evidence//
the extinction on our planet make me question the presence, of an infinite benevolence// 
but it's just my point of view, and your own I'll treat with tolerance and reverence//
life's absurd and I mauver with existential deference//
and don't take for truth the linguistic aesthetics and the eloquence//
we once thought that the universe was geocentric, and let's be honest that was egocentric, 
thought we were better because of our problematic brilliance until we found we are just another ape, it's bananas but maybe what we think is true is dependent on our temporalistic reference// I say I am rational but every now and then I give into an animalistic preference//

[Mephistopheles' verse] beat take a dark turn

life is a rollercoaster I've been coasting, having liberosis//
it's oneiric I'm inflicted with psychosis, bent over backwards for people now I am suffering from Scoliosis//I'm trynna get better view of the world I've been reading ancient scriptures, learning gnosis// I wasn't born this wicked, It is something I acquired through osmosis//I am bold and brilliant, won't swallow it gives me metabolic acidosis//

I am the one, and got no eponym you can't, name nobody after me// integration
I use these cadences, as gadgetry for anarchy//
I don't feel no romancy, we ain't having chemistry, I am lacking valency//No bonds, no empathy//

the more they say to me that life ain't meaningless the more I find it to be meaning less, born a skeptic made apathic//
I am Socratic with the questions//
the annihilistic nihilist will leave ya in an epistemic epidemic//

in the cave of Plato, gazing at shadow's and I am asking what's beyond us// 
the style is deep and I am crawling through the depths of wonder//
I've battling befuddlements, and have been making blunders//
I count on me and I am learning math because there's strength in numbers//

got potential, and momentum, like a divergent function I ain't have a limit//
all you wack mcs I am your antithesis//
but I ain't about the dissing, I spending time in finding reason for reason, doing metathinking//
But you rub me wrong you'll feel the friction, that's just basic physics//

When it comes to making waves I am sinusoidal//
The real McCoy//
I am not a square not even trapezoidal//
me and you'll equating to not adding up's the most beautiful equation next's to Lenard Euler's//
When I am going age sh*t I not anthropoidal//
let'em judge the kid I'll let my music be my lawyer//


[Marcane's turn]: beat is lowered and base is amplified
Allow me to air my aversions and annoyances alphabetically// arousing aggravations and anarchy//
 I have artfully amassed alliterations//
 I am actively aiming at annulling art from artificial by audaciously articulating alterative alchemy//
Babbling bombastic buffoons are bombarded with verbal barbaric brutality//
Blurting bemusing befuddlements is not betoken brilliance//
Best beware of boisterous blowhards who botching bloated billets when better would do brevity//
 Connor's crafting conflagrations combusting contenders//
 cause his capable of constructing cadences that cut through the cacophony of his conspires using confounding cantas conjuring with calculated candor//

""",
"""
Glasshouse Epiphany

Verse:
grew up in a glasshouse with mirrors static//(1)
no reflection just a perfect image//(1)
Privileged—this is the life they said I’m given//(1)
and that I'd be dead if I ever think of leaving//(1)

Had a freind's house, had a playhouse in the glasshouse//(1.5)
had an echo chamber where we all made the same sound//(1.5)
Couldn't hear my own thoughts cause everything was so loud//(1.5)
ya not allowed to go play outside stay inside and just watch how everything will playout//(2)

ya in a glasshose so it's okay to walk on glass//(1)
just stay in line and watch your steps//(1)
follow the steps of the one who came before don't leave a gab//(1.5)
mephistopheles will fill in there//(1)
but I guess I wasn't feeling that//(1)
because...

Chorus
Tried all I could to be fitting in//(1)
but I wasn't all I could be by fitting in//(1)
I saw the cracks and asymetry//(1)
Or maybe it was the trickry from mephistopheles//(1.)
almost told the madhouse to let me in//(1)
when I had the glasshouse epiphany//(1)
because I tried all I could to be fitting in//(1)
but I wasn't all I could be by fitting in//(1)

Verse 2
had a window view but I struggled with that because I saw the world through the (pain/pane)//(2)
wanted the bigger picture no just the frame//(1)
wanna show my true colors inside of me I got some paint//(1)

threw stones at the glasshouse now I am walking on shattered glass with my fractured self//(2)
I got broken dreams and nightmares that are scattered right and left//(1)

Who I am and who I was are antithesis//(1)
protagonist now antegonist//(1)
Who I am and who I'll be are ambivalent//(1)
me myself and I aren't equivalent//(1)
it's marcane, millmatic and mephistopheles//(1)
trynna give the world a feel for my philosphies//(1)
to be finding meaning I created my dictionary//(1)
when told to close my eyes pray I can't, needing vision I'm visionary//(2)

Chorus
Tried all I could to be fitting in//(1)
but I wasn't all I could be by fitting in//(1)
I saw the cracks and asymetry//(1)
Or maybe it was the trickry from mephistopheles//(1.)
almost told the madhouse to let me in//(1)
when I had the glasshouse epiphany//(1)
because I tried all I could to be fitting in//(1)
but I wasn't all I could be by fitting in//(1)

bridge
I see the stars in the shattered glass//
what was broken lets light to pass//
is heaven real I've lived throught hell//
I see the stars and reach out my hands//


Chorus
Tried all I could to be fitting in//(1)
but I wasn't all I could be by fitting in//(1)
I saw the cracks and asymetry//(1)
Or maybe it was the trickry from mephistopheles//(1.)
almost told the madhouse to let me in//(1)
when I had the glasshouse epiphany//(1)
because I tried all I could to be fitting in//(1)
but I wasn't all I could be by fitting in//(1)

"""
]

songs = [
    {
        "id": 0,
        "text":lyrics[0],
        "tags":{
            "title": "Visit form the past",
            "themes":[
                "existentialism",
                "skepticism",
                "darkness"
            ]
        }
    },
    {
        "id":1,
        "text": lyrics[1],
        "tags": {
            "title": "Philosophical Freestyle",
            "themes": [
                "existentialism",
                "skepticism",
                "darkness"
            ]
        }
    },
    {
        "id":2,
        "text": lyrics[2],
        "tags": {
            "title": "Glasshouse Ephiphany",
            "themes": [
                "glasshouse",
                "self-discovery",
                "freedom"
            ]
        }
    }
]
# for uid, text in enumerate(lyrics):
#     embeddings.index({"id": uid, "text": text})

for song in songs:
    embeddings.index(song)

# commit to save the index
# embeddings.commit()

# chat loop
try:
    # embeddings.load()
    print("LyricBot 🎶: Ask me anything related to your lyrics")
    question = input("You: ")
    while True:
        if question.lower() in ["quit", "exit"]:
            print("\nLyricBot🎶: Goodbye! Keep writing great lyrics!")
            break
        #find relevent lyrics
        results = embeddings.search(question, 3)
        if results and question.strip():
            # uid, score = results[0]
            # context = lyrics[uid]
            # answer = qa(question=question, context=context)
            # print(f'LyricBot🎶: {answer['answer']}')
            for r in results:
                uid, score = r  # unpack tuple
                data = songs[uid]  # grab the original song dict by id
                print(f"LyricBot🎶: '{data['tags']['title']} themes: {', '.join(data['tags']['themes'])}'")

        else:
            print("LyricBot🎶: Hmm, I don't know that one")
except KeyboardInterrupt:
    print("\nLyricBot🎶: Goodbye! Keep writing great lyrics!")
except Exception as e:
    print(f'There was an error: {e}')