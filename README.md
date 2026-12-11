# AI Video Studio v0.1
Local-first storyboard production. Ponte Dom pilot: 27 Italian scenes, 310 seconds.

## Windows setup
Install Python 3.11, Git and FFmpeg (on PATH).
```powershell
git clone https://github.com/TheBestJob/ai-video-studio.git
cd ai-video-studio
python -m pip install -r requirements.txt
python -m uvicorn app.main:app
```
Open http://127.0.0.1:8000. Uploads are stored locally under workspace/uploads. Do not expose this unauthenticated service publicly.

## Render
Create examples/ponte-dom/media and add two-shot.jpg, woman.jpg and stefano.jpg. Edit project.json to assign each scene's audio (relative path) or video. For video audio, extract separately using ffmpeg -i input.mp4 -vn -ac 1 -ar 24000 voice.wav and assign that WAV in the manifest. Without an audio field the scene is silent. The renderer loops visuals and pads short audio; long audio is truncated to scene duration. Review timing before final production.
```powershell
python -m app.render examples/ponte-dom/project.json --out output/preview.mp4
```
Produces a 720p MP4 and scene-level SRT. The upload UI is intake only; assign uploaded media manually in the manifest. No automatic voice cloning or lip sync yet. Use consented, commercially permitted media. Next milestone: licence-checked GPU voice and animation adapters, then a short proof of concept. No private media committed.
