import json
from pathlib import Path
def load_project(path):
    data=json.loads(Path(path).read_text(encoding="utf-8"))
    if not data.get("scenes"): raise ValueError("No scenes")
    for s in data["scenes"]:
        if float(s["duration"])<=0: raise ValueError("Invalid duration")
        for k in ("image","video","audio"):
            if s.get(k) and (Path(s[k]).is_absolute() or ".." in Path(s[k]).parts): raise ValueError("Unsafe path")
    return data
def srt_time(seconds):
    h,r=divmod(round(seconds*1000),3600000)
    m,r=divmod(r,60000)
    s,ms=divmod(r,1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"
def subtitles(data):
    t=0
    cues=[]
    for i,s in enumerate(data["scenes"],1):
        end=t+float(s["duration"])
        cues.append(f'{i}\n{srt_time(t)} --> {srt_time(end)}\n{s.get("dialogue","")}\n')
        t=end
    return "\n".join(cues)
