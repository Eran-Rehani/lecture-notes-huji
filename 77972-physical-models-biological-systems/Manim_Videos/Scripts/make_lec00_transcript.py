"""Write Lec00_Introduction_Transcript.md from the timing table."""

import json
from pathlib import Path

from build_lec00_audio import BEATS

HERE = Path(__file__).resolve().parent
TIMING = json.loads((HERE / "lec00_timing.json").read_text())
OUT = HERE / "77972_Lec00_Introduction_Transcript.md"
TOTAL = TIMING.pop("_total") / 30


def stamp(seconds):
    return f"{int(seconds) // 60:02d}:{int(seconds) % 60:02d}"


lines = [
    "# Introduction -- Lecture 0 (13 October 2026)",
    "",
    "Course 77972 -- Physical Models of Biological Systems. Narrated explainer following",
    "`Lecture_Summaries/Lec00_Introduction.tex`.",
    f"Runtime {stamp(TOTAL)} · 1920×1080 · 30 fps · stereo AAC narration.",
    "",
    "| Section | Starts | Beat |",
    "| --- | --- | --- |",
]
section_start = {}
for beat, chapter, heading, _text in BEATS:
    section_start.setdefault(chapter, TIMING[beat]["start"] / 30)
    lines.append(f"| {chapter} | {stamp(section_start[chapter])} | {heading} |")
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
    "- Notation and explanations follow `Lecture_Summaries/Lec00_Introduction.tex`,",
    "  course 77972, Semester A, 2026--2027 (Lecture 0, 13 October 2026).",
    "- Narration synthesised with edge-tts (en-US-AndrewNeural, −4 % rate); every beat",
    "  boundary is measured from the audio, so animation cues are locked to the spoken",
    "  sentence. All figures are schematic.",
    "- Rendered with ManimCE at 1920×1080, 30 fps; narration muxed as stereo 48 kHz AAC.",
    "",

]

OUT.write_text("\n".join(lines))
print(f"wrote {OUT} ({len(lines)} lines)")
