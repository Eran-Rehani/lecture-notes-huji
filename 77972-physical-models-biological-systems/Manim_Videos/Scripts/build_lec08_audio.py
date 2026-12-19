"""Generate measured Fish Audio clips and frame-exact stereo narration."""
import ast
import json
import math
import wave
from build_lec04_audio import request, duration
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
STEM = "Lec08_Transcriptional_Bursts_and_Feedback"
WORK = HERE.parent / "media" / "lec08_fish_audio"
MODEL = "fish-audio/s3-pro:free"

def main():
    endpoints = json.loads(request("models/" + MODEL + "/endpoints"))["data"]["endpoints"]
    assert any(e["tag"] == "fish-audio" and e["status"] == 0 and all(float(e["pricing"][k]) == 0 for k in ("prompt", "completion")) for e in endpoints)
    tree = ast.parse((HERE / (STEM + ".py")).read_text())
    story = ast.literal_eval(next(n.value for n in tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "STORY" for t in n.targets)))
    WORK.mkdir(parents=True, exist_ok=True)
    frames, measured, paths = [], [], []
    transcript = ["# Lecture 08 — Transcriptional Bursts and Feedback", ""]
    position = 0
    for title, beats in story:
        seconds = position // 30
        transcript += [f"## {seconds//60:02d}:{seconds%60:02d} {title}", ""]
        for _, _, narration in beats:
            i = len(frames)
            clip = WORK / f"{i:02d}.mp3"
            if not clip.exists():
                candidate = clip.with_suffix(".part")
                candidate.write_bytes(request("audio/speech", {"model": MODEL, "input": narration, "response_format": "mp3", "provider": {"only": ["fish-audio"], "allow_fallbacks": False}}))
                duration(candidate)
                candidate.rename(clip)
            seconds = duration(clip)
            length = math.ceil((seconds + 0.65) * 30)
            wav = WORK / f"{i:02d}.wav"
            subprocess.run(["ffmpeg","-v","error","-y","-i",str(clip),"-af",f"aresample=48000,apad,atrim=end_sample={length*1600}","-ac","2","-ar","48000",str(wav)],check=True)
            with wave.open(str(wav)) as audio:
                assert (audio.getnchannels(),audio.getframerate(),audio.getnframes()) == (2,48000,length*1600)
            frames.append(length)
            measured.append({"beat":i,"source_seconds":seconds,"target_frames":length,"start_frame":position})
            position += length
            paths.append(wav)
            transcript += [narration, ""]
            print(f"Beat {i+1}: {seconds:.2f}s / {position/30:.1f}s",flush=True)
    silence = WORK / "closing.wav"
    subprocess.run(["ffmpeg","-v","error","-y","-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-t","2",str(silence)],check=True)
    paths.append(silence)
    playlist = WORK / "concat.txt"
    playlist.write_text("".join(f"file '{p.name}'\n" for p in paths))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",str(playlist),"-c:a","pcm_s16le",str(WORK/"narration.wav")],check=True)
    with wave.open(str(WORK/"narration.wav")) as audio:
        assert audio.getnframes() == (position+60)*1600
    (HERE/"lec08_timing.json").write_text(json.dumps(frames,indent=2))
    (HERE/"lec08_fish_audio_measurements.json").write_text(json.dumps(measured,indent=2))
    output = HERE.parent/"Transcripts"/(STEM+"_Transcript.md")
    if output.exists():
        assert output.read_text() == "\n".join(transcript), "Existing transcript differs"
    else:
        output.write_text("\n".join(transcript))

if __name__ == "__main__":
    main()
