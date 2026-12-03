"""Write Lec01_Introduction_and_Modelling_Cycle_Transcript.md from the timing table."""

import json
from pathlib import Path

from build_lec01_audio import BEATS

HERE = Path(__file__).resolve().parent
TIMING = json.loads((HERE / "lec01_timing.json").read_text())
OUT = HERE / "Lec01_Introduction_and_Modelling_Cycle_Transcript.md"
TOTAL = TIMING.pop("_total") / 30


def stamp(seconds):
    return f"{int(seconds) // 60:02d}:{int(seconds) % 60:02d}"


lines = [
    "# Introduction and hidden HIV turnover — Lecture 1 (13 October 2026)",
    "",
    "Course 77972 — Physical Models of Biological Systems. Narrated explainer following",
    "`Lecture_Summaries/Lec00_Introduction.tex` and `Lecture_Summaries/Lec01_Modelling_and_HIV_Dynamics.tex`.",
    f"Runtime {stamp(TOTAL)} · 1920×1080 · 30 fps · stereo AAC narration.",
    "",
    "| Scene | Starts | Content |",
    "| --- | --- | --- |",
]
chapter_start = {}
for beat, chapter, heading, _text in BEATS:
    chapter_start.setdefault(chapter, TIMING[beat]["start"] / 30)
    lines.append(f"| {chapter} | {stamp(chapter_start[chapter])} | {heading} |")
lines.append("")

current = None
for beat, chapter, heading, text in BEATS:
    start = TIMING[beat]["start"] / 30
    if chapter != current:
        current = chapter
        lines += [f"## {stamp(start)} {chapter}", ""]
    lines += [f"### {stamp(start)} {heading}", "", text, ""]

lines += [
    "## Source and method",
    "",
    "- Notation and derivations follow the course summaries for Chapter 0 and Chapter 1; the",
    "  HIV model is the minimal two-population model of Perelson and co-workers.",
    "- Narration synthesised with edge-tts (en-US-AndrewNeural, −4 % rate); every beat boundary",
    "  is measured from the audio, so animation cues are locked to the spoken sentence.",
    "- Figures are schematic and labelled as such; numerical values (2 mL/min, 20 mL, 10 min;",
    "  k_I = 1/day, k_V = 2/day) are the worked examples from the notes.",
    "",
]

OUT.write_text("\n".join(lines))
print(f"wrote {OUT} ({len(lines)} lines)")
