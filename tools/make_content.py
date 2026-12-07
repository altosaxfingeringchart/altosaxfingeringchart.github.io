import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
Y = "https://www.yamaha.com/en/musical_instrument_guide/saxophone/"
hubs = {
 "play": ("Playing","How to Play the Alto Saxophone","Posture, breathing, embouchure, transposition and playing techniques for saxophone players.",1),
 "parts": ("Parts","Saxophone Parts and How They Work","Part names, reeds, the conical bore and how saxophone design shapes the sound.",2),
 "gear": ("Choosing","Choosing a Saxophone, Reed and Mouthpiece","What to check before buying a first saxophone, reed or mouthpiece.",3),
 "care": ("Care","Saxophone Care and Maintenance","Assembly, daily cleaning, periodic maintenance and troubleshooting.",4),
 "history": ("History","Saxophone History and Family","Where the saxophone came from, its family members and where it is used.",5),
 "making": ("Making","How a Saxophone Is Made","From brass sheet to finished instrument, stage by stage.",6),
}
# hub, slug, source, title, description, keyword
A = [
("history","origins-of-the-saxophone","structure/","The Origins of the Saxophone","Who invented the saxophone, when and why: the story behind the instrument.","history of the saxophone"),
("history","saxophone-family","structure/structure002.html","The Saxophone Family: Soprano to Baritone","Compare the main saxophone types by size, key and range, and see where the alto fits.","types of saxophones"),
("history","uses-of-the-saxophone","structure/structure003.html","What Is the Saxophone Used For?","Where you hear saxophones: concert bands, jazz, classical and popular music.","uses of the saxophone"),
("parts","saxophone-parts-names","mechanism/","Saxophone Parts: Names and Functions","Learn the name and job of each saxophone part, from mouthpiece to bell.","saxophone parts"),
("parts","what-is-a-saxophone-reed","mechanism/mechanism002.html","What Is a Saxophone Reed?","How the reed makes sound, what it is made of and why it matters.","saxophone reed"),
("parts","conical-bore-saxophone","mechanism/mechanism003.html","Why the Saxophone Has a Conical Bore","What a conical bore is and how it affects pitch, overtones and fingering.","saxophone conical bore"),
("parts","jazz-vs-classical-saxophone","mechanism/mechanism004.html","Jazz vs Classical Saxophone: What Differs","How setups and sound differ between jazz and classical playing.","jazz vs classical saxophone"),
("play","saxophone-basic-position","play/","How to Hold a Saxophone: The Basic Position","Strap height, posture and hand position for playing sitting or standing.","how to hold a saxophone"),
("play","saxophone-transposition","play/play003.html","Is the Alto Sax a Transposing Instrument?","How written and concert pitch relate on E♭ and B♭ saxophones.","alto sax transposition"),
("play","saxophone-breathing","play/play004.html","Saxophone Breathing: How to Control Your Air","Breathing basics and simple exercises for a steady saxophone tone.","saxophone breathing exercises"),
("play","saxophone-embouchure","play/play005.html","Saxophone Embouchure for Beginners","How to place your lips and teeth on the mouthpiece, with common mistakes.","saxophone embouchure"),
("play","saxophone-techniques","play/play006.html","Saxophone Techniques: Vibrato, Tonguing and More","An overview of common and extended saxophone performance techniques.","saxophone techniques"),
("making","saxophone-metal","manufacturing/","What Metal Is a Saxophone Made Of?","The brass and other materials used in saxophones and their finishes.","what are saxophones made of"),
("making","making-the-bell","manufacturing/manufacturing002.html","How a Saxophone Bell Is Made","The steps that turn flat metal into a flared saxophone bell.","how saxophone bell is made"),
("making","making-the-bow","manufacturing/manufacturing003.html","How the Saxophone Bow Is Made","Forming the U-shaped bow that joins the body to the bell.","saxophone bow"),
("making","joining-bell-and-bow","manufacturing/manufacturing004.html","Joining the Saxophone Bell and Bow","How the bell and bow are fitted together during manufacturing.","saxophone bell assembly"),
("making","making-the-body","manufacturing/manufacturing005.html","How the Saxophone Body Is Made","Shaping the body tube and preparing its tone holes.","saxophone body manufacturing"),
("making","making-the-neck","manufacturing/manufacturing006.html","How a Saxophone Neck Is Made","Why the neck matters to tone and how it is formed.","saxophone neck"),
("making","assembly-and-finishing","manufacturing/manufacturing007.html","Saxophone Assembly and Finishing","Fitting keys and pads, finishing and final checks.","how a saxophone is made"),
("gear","reed-and-mouthpiece","selection/selection002.html","How to Choose a Saxophone Reed and Mouthpiece","Reed strength, mouthpiece opening and what suits a beginner.","saxophone reed and mouthpiece"),
("gear","beginner-saxophone","selection/selection003.html","Choosing a Beginner Saxophone","What a first-time buyer should compare before choosing an instrument.","beginner saxophone"),
("care","assembling-a-saxophone","maintenance/","How to Assemble a Saxophone Safely","Put your saxophone together step by step without bending keys.","how to assemble a saxophone"),
("care","cleaning-after-playing","maintenance/maintenance002.html","Saxophone Care After Playing","Swab, dry and store your saxophone and reed after each session.","how to clean a saxophone"),
("care","weekly-maintenance","maintenance/maintenance003.html","Weekly Saxophone Maintenance Checklist","The small weekly jobs that keep keys and pads working.","saxophone maintenance"),
("care","occasional-maintenance","maintenance/maintenance004.html","Occasional Saxophone Maintenance","Less frequent care tasks and when to visit a repair technician.","saxophone servicing"),
("care","troubleshooting","maintenance/maintenance005.html","Saxophone Troubleshooting: Common Problems","Squeaks, notes that will not sound and sticky pads: what to check.","saxophone troubleshooting"),
]
q = lambda s: '"' + s.replace('"','\\"') + '"'
for slug,(link,title,desc,w) in hubs.items():
    d = root/"content"/slug; d.mkdir(parents=True, exist_ok=True)
    (d/"_index.md").write_text(f"---\ntitle: {q(title)}\nlinkTitle: {q(link)}\ndescription: {q(desc)}\nweight: {w}\n---\n\n{desc} Start with the [alto sax fingering chart](/) if you need a note right now.\n")
count = {}
for hub,slug,src,title,desc,kw in A:
    count[hub] = count.get(hub,0)+1
    (root/"content"/hub/f"{slug}.md").write_text(
        f"---\ntitle: {q(title)}\nseo_title: {q(title)}\ndescription: {q(desc)}\nslug: {q(slug)}\n"
        f"keywords: [{q(kw)}]\ndate: 2026-12-05\nlastmod: 2026-12-05\ndraft: false\nweight: {count[hub]}\n"
        f"reference_url: {q(Y+src)}\n---\n")
print(len(A), "articles", len(hubs), "hubs", max(len(a[3]) for a in A), "max title", max(len(a[4]) for a in A), "max desc")
