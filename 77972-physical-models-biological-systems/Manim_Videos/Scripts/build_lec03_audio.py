"""Generate sample-aligned Kokoro audio, timing, and the transcript.

Pass the Kokoro model and voice bank paths. Use an environment with kokoro-onnx
installed. The storyboard is read without importing Manim.
"""
import ast
import json
import sys
import wave
from pathlib import Path

import numpy as np
from kokoro_onnx import Kokoro

HERE = Path(__file__).resolve().parent
STEM = "Lec03_Discrete_Distributions_and_Luria_Delbruck"
RATE = 24000
FPS = 30
SAMPLES_PER_FRAME = RATE // FPS


def main():
    source = ast.parse((HERE / f"{STEM}.py").read_text())
    story = next(ast.literal_eval(node.value) for node in source.body
                 if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
                 and node.targets[0].id == "STORY")
    model = Kokoro(*sys.argv[1:])
    media = HERE / "media"
    media.mkdir(exist_ok=True)
    transcript = [
        "# 77972 Lecture 03 — Discrete distributions and the Luria–Delbrück fluctuation test",
        "Recording 2026-11-03 · 77972 2026-11-03 שעור א · Session `9c67909c-e195-4f20-8755-b4ee006ad172`",
        f"Source: `../Lecture_Summaries/{STEM}.tex`",
    ]
    timing = []
    cursor = 0
    with wave.open(str(media / "lec03_narration.wav"), "wb") as wav:
        wav.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        for title, beats in story:
            second = cursor // FPS
            transcript.append(f"## {second // 60:02d}:{second % 60:02d} {title}")
            for _, _, narration in beats:
                clip, sample_rate = model.create(narration, voice="am_michael", speed=1.10)
                assert sample_rate == RATE and np.isfinite(clip).all() and len(clip) > RATE
                speech_frames = (len(clip) + SAMPLES_PER_FRAME - 1) // SAMPLES_PER_FRAME
                lead, tail = 9, 13
                frames = lead + speech_frames + tail
                audio = np.pad(clip, (lead * SAMPLES_PER_FRAME,
                                      (frames - lead) * SAMPLES_PER_FRAME - len(clip)))
                wav.writeframesraw((np.clip(audio, -1, 1) * 32767).astype("<i2").tobytes())
                timing.append(dict(start=cursor, end=cursor + frames, speech_samples=len(clip)))
                cursor += frames
                transcript.append(narration)
                print(f"Beat {len(timing):02}: {len(clip)/RATE:.2f}s, end {cursor/FPS:.2f}s", flush=True)
        wav.writeframesraw(bytes(2 * RATE * 2))
        assert wav.getnframes() == (cursor + 2 * FPS) * SAMPLES_PER_FRAME
    (HERE / "lec03_timing.json").write_text(json.dumps(timing, indent=2) + "\n")
    (HERE / f"{STEM}_Transcript.md").write_text("\n\n".join(transcript) + "\n")


if __name__ == "__main__":
    main()
