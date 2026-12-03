"""Build beat-aligned English narration and its timestamped transcript.

Run with a Python environment containing kokoro-onnx and pass the model and
voice-bank paths as the two arguments. Render the Manim scene afterwards.
"""
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from kokoro_onnx import Kokoro

HERE = Path(__file__).resolve().parent
STEM = "Lec02_Cell_Kinetics_and_Information"
FPS = 30
PADDING = 60
LEAD = 6
TAIL = 12


def pace(clip, rate):
    """Raise speech tempo slightly while preserving pitch and frame padding."""
    pcm = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(rate), "-ac", "1",
         "-i", "pipe:0", "-af", "atempo=1.065", "-f", "f32le", "pipe:1"],
        input=np.asarray(clip, dtype="<f4").tobytes(),
    )
    return np.frombuffer(pcm, dtype="<f4")


def main():
    model = Kokoro(*sys.argv[1:])
    chapters = json.loads((HERE / "lec02_story.json").read_text())
    cursor = 0
    timing = {}
    transcript = [
        "# 77972 Lecture 02 — Cell kinetics and information",
        "Recording date: 2026-10-20. Session: `7fda09d5-619a-4138-a12d-b4e000575d9f`.",
        "Source: `../Lecture_Summaries/Lec02_Cell_Kinetics_and_Information.tex`.",
    ]
    tracks = []
    rate = 24000
    samples_per_frame = rate // FPS
    for chapter in chapters:
        seconds = cursor // FPS
        transcript.append(f"## {seconds // 60:02d}:{seconds % 60:02d} {chapter['title']}")
        for beat in chapter["beats"]:
            narration = beat["narration"]
            clip, clip_rate = model.create(narration, voice="am_michael", speed=1.14)
            assert clip_rate == rate and np.isfinite(clip).all() and len(clip) > rate
            clip = pace(clip, rate)
            speech_frames = (len(clip) + samples_per_frame - 1) // samples_per_frame
            end = cursor + LEAD + speech_frames + TAIL
            timing[beat["key"]] = dict(start=cursor, end=end, speech_samples=len(clip))
            tracks.append(np.pad(clip, (LEAD * samples_per_frame,
                                        (speech_frames + TAIL) * samples_per_frame - len(clip))))
            transcript.append(narration)
            print(beat["key"], f"speech={len(clip)/rate:.3f}s", f"cumulative={end/FPS:.3f}s", flush=True)
            cursor = end
    tracks.append(np.zeros(PADDING * samples_per_frame, dtype=np.float32))
    audio = np.concatenate(tracks)
    assert len(audio) == (cursor + PADDING) * samples_per_frame
    with wave.open(str(HERE / "media" / "lec02_narration.wav"), "wb") as wav:
        wav.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        wav.writeframes((np.clip(audio, -1, 1) * 32767).astype("<i2").tobytes())
    (HERE / "lec02_timing.json").write_text(json.dumps(timing, indent=2) + "\n")
    (HERE / f"{STEM}_Transcript.md").write_text("\n\n".join(transcript) + "\n")


if __name__ == "__main__":
    main()
