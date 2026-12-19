"""Mux and verify Lecture 08 from the measured StrictSync render."""
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STEM = "Lec08_Transcriptional_Bursts_and_Feedback"
VIDEO = ROOT / "media" / "videos" / STEM / "1080p30" / "Lecture08.mp4"
AUDIO = ROOT / "media" / "lec08_fish_audio" / "narration.wav"
OUTPUT = ROOT / (STEM + ".mp4")
CANDIDATE = ROOT / "media" / (STEM + ".candidate.mp4")

def probe(path):
    return json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-of","json",str(path)]))["streams"]

def main():
    expected = sum(json.loads((HERE/"lec08_timing.json").read_text())) + 60
    video = probe(VIDEO)[0]
    assert int(video["nb_frames"]) == expected, (video["nb_frames"],expected)
    assert not OUTPUT.exists(), f"Refusing to replace {OUTPUT}"
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(VIDEO),"-i",str(AUDIO),"-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000","-ac","2","-movflags","+faststart",str(CANDIDATE)],check=True)
    v,a = probe(CANDIDATE)
    assert (v["codec_name"],v["width"],v["height"],v["avg_frame_rate"],int(v["nb_frames"])) == ("h264",1920,1080,"30/1",expected)
    assert (a["codec_name"],a["sample_rate"],a["channels"]) == ("aac","48000",2)
    assert abs(float(a["duration"])-expected/30)<.05
    subprocess.run(["ffmpeg","-v","error","-xerror","-i",str(CANDIDATE),"-map","0:v:0","-map","0:a:0","-f","null","-"],check=True)
    CANDIDATE.rename(OUTPUT)
    print(f"Verified {expected} frames; {expected/30:.3f}s; H.264 1080p30; AAC 48 kHz stereo")
    print(OUTPUT)

if __name__=="__main__":
    main()
