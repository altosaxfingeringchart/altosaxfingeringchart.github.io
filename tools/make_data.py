"""Single source of truth for fingerings. Writes data/fingerings.json."""
import json, pathlib
L = ["L1","L2","L3"]; R = ["R1","R2","R3"]
base = [  # written MIDI, keys, alternates
 (58, L+R+["lC","lBb"]), (59, L+R+["lC","lB"]), (60, L+R+["lC"]), (61, L+R+["lC","lCs"]),
 (62, L+R), (63, L+R+["Eb"]), (64, L+["R1","R2"]), (65, L+["R1"]),
 (66, L+["R2"], [("Side F# key", L+["R1","aFs"])]),
 (67, L), (68, L+["Gs"]), (69, ["L1","L2"]),
 (70, ["L1","bis"], [("Side B♭ key", ["L1","L2","sBb"]), ("One-and-one", ["L1","R1"])]),
 (71, ["L1"]), (72, ["L2"], [("Side C key", ["L1","sC"])]), (73, []),
]
notes = {m: (k, a[0] if a else []) for m, k, *a in base}
for m in range(74, 85):          # D5..C6 = D4..C5 plus octave key
    k, a = notes[m-12]
    notes[m] = (["oct"]+k, [(n, ["oct"]+x) for n, x in a])
notes[85] = (["oct"], [])
notes[86] = (["oct","pD"], [])
notes[87] = (["oct","pD","pEb"], [])
notes[88] = (["oct","pD","pEb","sE"], [])
notes[89] = (["oct","pD","pEb","pF","sE"], [])
notes[90] = (["oct","pD","pEb","pF","sE","hFs"], [])

NAMES = ["C","C♯","D","E♭","E","F","F♯","G","G♯","A","B♭","B"]
ENH = {1:"D♭",3:"D♯",6:"G♭",8:"A♭",10:"A♯"}
CONCERT = ["C","D♭","D","E♭","E","F","F♯","G","A♭","A","B♭","B"]
KEY = {"oct":"octave key","L1":"left 1","L2":"left 2","L3":"left 3","bis":"bis key","Gs":"G♯ key",
 "lCs":"low C♯ key","lB":"low B key","lBb":"low B♭ key","pD":"palm D","pEb":"palm E♭","pF":"palm F",
 "R1":"right 1","R2":"right 2","R3":"right 3","sBb":"side B♭","sC":"side C","sE":"side high E",
 "hFs":"high F♯ key","aFs":"side F♯ key","Eb":"low E♭ key","lC":"low C key"}
ORDER = list(KEY)
srt = lambda k: sorted(k, key=ORDER.index)
text = lambda k: ", ".join(KEY[x] for x in srt(k)) or "all keys open"
name = lambda m: f"{NAMES[m%12]}{m//12-1}"
out = []
for m in sorted(notes):
    k, alts = notes[m]
    v = [{"label":"Standard" if m not in (70,82) else "Bis key","keys":srt(k),"text":text(k)}]
    v += [{"label":n,"keys":srt(x),"text":text(x)} for n,x in alts]
    full = name(m) + (f" / {ENH[m%12]}{m//12-1}" if m%12 in ENH else "")
    reg = "Low" if m < 62 else "Middle" if m < 74 else "Upper" if m < 86 else "Palm keys"
    out.append({"midi":m,"id":name(m).replace("♯","s").replace("♭","b"),"name":name(m),"full":full,
      "concert":f"{CONCERT[(m-9)%12]}{(m-9)//12-1}","register":reg,"variants":v})
root = pathlib.Path(__file__).resolve().parent.parent
(root/"data/fingerings.json").write_text(json.dumps({"keys":KEY,"notes":out}, ensure_ascii=False, indent=1))
print(len(out), "notes")
