import argparse, subprocess, tempfile
from pathlib import Path
from .project import load_project, subtitles
def render(project, output):
    project,output=Path(project),Path(output)
    data=load_project(project)
    output.parent.mkdir(parents=True,exist_ok=True)
    def media(name):
        p=(project.parent/name).resolve()
        if not p.is_relative_to(project.parent.resolve()) or not p.is_file(): raise ValueError("Missing or unsafe media: "+name)
        return str(p)
    def run(args): subprocess.run(["ffmpeg","-y","-loglevel","error"]+args,check=True)
    with tempfile.TemporaryDirectory() as d:
        root=Path(d)
        clips=[]
        for i,s in enumerate(data["scenes"]):
            duration=str(s["duration"])
            src=media(s.get("video") or s["image"])
            args=(["-stream_loop","-1"] if s.get("video") else ["-loop","1","-framerate","25"])+["-i",src]
            if s.get("audio"): args+=["-i",media(s["audio"])]
            else: args+=["-f","lavfi","-i","anullsrc=r=48000:cl=stereo"]
            clip=root/f"{i:03}.mp4"
            run(args+["-map","0:v:0","-map","1:a:0","-af","apad","-t",duration,"-vf","scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1","-r","25","-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-ac","2","-ar","48000",str(clip)])
            clips.append(clip)
        listing=root/"concat.txt"
        listing.write_text("".join(f"file '{p.name}'\n" for p in clips))
        run(["-f","concat","-safe","0","-i",str(listing),"-c","copy",str(output)])
    output.with_suffix(".srt").write_text(subtitles(data),encoding="utf-8")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("project")
    p.add_argument("--out",default="output/preview.mp4")
    a=p.parse_args()
    render(a.project,a.out)
