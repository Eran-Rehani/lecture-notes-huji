"""Rebuild Lecture 04 narration while preserving the published transcript times."""
import ast
import json
import os
import subprocess
import urllib.request
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE.parent / "media" / "lec04_fish_audio"
MODEL = "fish-audio/s3-pro:free"
BASE = "https://openrouter.ai/api/v1/"
HEADERS = {"Authorization": "Bearer " + os.environ["OPENROUTER_API_KEY"]}


def request(path, body=None):
    headers = HEADERS | {"Content-Type": "application/json"}
    data = json.dumps(body).encode() if body is not None else None
    with urllib.request.urlopen(urllib.request.Request(BASE + path, data, headers), timeout=180) as response:
        return response.read()


def duration(path):
    return float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=nw=1:nk=1", str(path)
    ]))


def main():
    endpoints = json.loads(request("models/" + MODEL + "/endpoints"))["data"]["endpoints"]
    assert any(
        item["tag"] == "fish-audio"
        and float(item["pricing"]["prompt"]) == float(item["pricing"]["completion"]) == 0
        and item["status"] == 0
        for item in endpoints
    ), "Required free Fish Audio endpoint unavailable"
    tree = ast.parse((HERE / "Lec04_Mutation_Rates_and_Diversity.py").read_text())
    story = ast.literal_eval(next(
        node.value for node in tree.body if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "STORY" for target in node.targets)
    ))
    beats = [narration for _, scene in story for _, _, narration in scene]
    frames = json.loads((HERE / "lec04_timing.json").read_text())
    assert len(beats) == len(frames)
    WORK.mkdir(exist_ok=True, parents=True)
    paths = []
    measured = []
    for i, (narration, length) in enumerate(zip(beats, frames)):
        clip = WORK / f"{i:02d}.mp3"
        if not clip.exists():
            audio = request("audio/speech", {
                "model": MODEL, "input": narration, "response_format": "mp3",
                "provider": {"only": ["fish-audio"], "allow_fallbacks": False},
            })
            candidate = clip.with_suffix(".part")
            candidate.write_bytes(audio)
            duration(candidate)
            candidate.rename(clip)
        seconds = duration(clip)
        target = length / 30
        # Preserve published cue times with a modest pitch-preserving tempo adjustment.
        tempo = seconds / (target - 0.35)
        assert 0.5 <= tempo <= 2.0, f"Unexpected duration for beat {i}: {seconds}s"
        wav = WORK / f"{i:02d}.wav"
        subprocess.run([
            "ffmpeg", "-v", "error", "-y", "-i", str(clip),
            "-af", f"atempo={tempo},aresample=48000,apad,atrim=end_sample={length * 1600}",
            "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(wav)
        ], check=True)
        with wave.open(str(wav)) as audio:
            assert (audio.getnchannels(), audio.getframerate(), audio.getnframes()) == (2, 48000, length * 1600)
        paths.append(wav)
        measured.append({"beat": i, "source_seconds": seconds, "target_frames": length, "tempo": tempo})
        print(f"Beat {i+1}/{len(beats)}: {seconds:.2f}s, tempo {tempo:.3f}", flush=True)
    silence = WORK / "closing.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
                    "anullsrc=r=48000:cl=stereo", "-t", "2", str(silence)], check=True)
    paths.append(silence)
    playlist = WORK / "concat.txt"
    playlist.write_text("".join(f"file '{path.name}'\n" for path in paths))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0",
                    "-i", str(playlist), "-c:a", "pcm_s16le", str(WORK / "narration.wav")], check=True)
    with wave.open(str(WORK / "narration.wav")) as audio:
        assert audio.getnframes() == (sum(frames) + 60) * 1600
    (HERE / "lec04_fish_audio_measurements.json").write_text(json.dumps(measured, indent=2) + "\n")


if __name__ == "__main__":
    main()
