from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse
from pathlib import Path
from uuid import uuid4
import subprocess
app=FastAPI(title="AI Video Studio")
ROOT=Path("workspace/uploads")
@app.get("/",response_class=HTMLResponse)
def home():
    return """<!doctype html><meta charset=utf-8><title>AI Video Studio</title><style>body{background:#101827;color:white;font:18px system-ui;max-width:850px;margin:60px auto}section{background:#23324a;padding:25px;border-radius:16px}button{padding:12px;background:#67d8c5;border:0;border-radius:8px}</style><h1>AI Video Studio</h1><p>Local production workspace · Ponte Dom pilot</p><section><h2>Upload source media</h2><input id=f type=file multiple><button onclick=upload()>Upload</button><pre id=o></pre></section><p>Storyboard renderer available via command line. AI animation and voice cloning not yet integrated.</p><script>async function upload(){o.textContent='';for(const file of f.files){const d=new FormData();d.append('file',file);const r=await fetch('/upload',{method:'POST',body:d});o.textContent+=JSON.stringify(await r.json())+'\\n'}}</script>"""
@app.post("/upload")
async def upload(file:UploadFile=File(...)):
    ext=Path(file.filename or "").suffix.lower()
    if ext not in {".jpg",".jpeg",".png",".wav",".mp3",".mp4",".mov",".webp"}: raise HTTPException(400,"Unsupported media")
    ROOT.mkdir(parents=True,exist_ok=True)
    p=ROOT/(uuid4().hex+ext)
    total=0
    with p.open("wb") as out:
        while chunk:=await file.read(1048576):
            total+=len(chunk)
            if total>100*1048576:
                out.close();p.unlink();raise HTTPException(413,"100 MB limit")
            out.write(chunk)
    return {"file":p.name,"bytes":total}
