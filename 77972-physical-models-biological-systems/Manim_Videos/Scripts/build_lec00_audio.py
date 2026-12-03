"""Build the narration track and timing table for Lec00_Introduction.py

77972 -- Physical Models of Biological Systems, Lecture 0 (13 October 2026).
Covers Lecture_Summaries/Lec00_Introduction.tex: why living systems need
models, steady is not static, what a physical model contributes, the four
gifts of modelling, choosing a scale, and the modelling cycle.

Synthesises one clip per animation beat with espeak-ng (local TTS), pads each
clip with a short pause, concatenates them into a 48 kHz stereo WAV, measures
every beat boundary with ffprobe, and writes ``lec00_timing.json``: the frame
boundaries of every beat on the 30 fps render clock.  Run from this folder:

    python3 build_lec00_audio.py
"""

import json
import subprocess
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE / "media" / "lec00_audio"
OUT = WORK / "narration.wav"
TIMING_JSON = HERE / "lec00_timing.json"
FPS = 30
LEAD = 0.30          # silence before each beat
TAIL = 0.45          # silence after each beat
CLOSING = 1.60       # extra hold after the final beat

ESPEAK = "espeak-ng"
ESPEAK_SPEED = "80"
FFMPEG = "ffmpeg"
FFPROBE = "ffprobe"

# (beat id, chapter, on-screen heading, narration)
BEATS = [
    ("11", "Why living systems need models", "Lecture 0 -- Introduction",
     "Welcome to seven seven nine seven two, Physical Models of Biological Systems, "
     "lecture zero: Introduction. "
     "This lecture does not assume you want to become a theorist. It assumes you "
     "want to understand living systems well enough to predict them, test them, and "
     "intervene in them -- and for that, you need models. "
     "Start with the scale of the problem. An electron has charge, mass, spin, and "
     "that is essentially all there is to it. A single cell has thousands of "
     "interacting parts, and a person has trillions of cells. We cannot write down "
     "every force, track every molecule, and solve every equation. Reducing biology "
     "to elementary-particle physics is, for practical purposes, out of reach. The "
     "behavior of a living system emerges from its parts in ways we cannot simply "
     "add up. "
     "So we do something else. We choose a description: simple enough to calculate "
     "with, yet complete enough to explain what we measure. That is what a model is "
     "-- a deliberate simplification, not a failed attempt at completeness. Think of "
     "the ideal gas law: it ignores every collision of every molecule, yet it tells "
     "you the pressure of a balloon. A model throws away detail on purpose, so that "
     "what remains can be calculated. "
     "This lecture builds that idea step by step. First, why living systems are "
     "special objects to model -- they are open, they exchange with their "
     "surroundings, and they can change the conditions for life itself. Second, "
     "what a mathematical model actually contributes: variables, processes, "
     "relations, and consequences you did not put in by hand. Third, four things "
     "models give you: consistency, prediction, intuition, and inference. Fourth, "
     "how to choose a scale, from molecules to ecosystems, and when fluctuations or "
     "discreteness matter. Finally, the modelling cycle: formulate, solve, compare "
     "with data, revise. "
     "By the end, you will see the lecture's central theme in a concrete picture: a "
     "constant level can hide a rapid flow. A flat measurement is never, by itself, "
     "the end of the story. We will meet this picture again when we turn to HIV in "
     "the next lecture."),

    ("12", "Why living systems need models", "Life is open",
     "Living systems are not closed boxes. A cell takes matter and free energy from "
     "its surroundings and returns heat and waste. An organism eats, breathes, and "
     "excretes. A forest takes up carbon, water, and light, and returns oxygen, "
     "heat, and leaf litter. Life is maintained by continuous exchange, not by "
     "isolation. If you seal a cell off from its surroundings, it dies -- not "
     "because something essential was removed, but because the exchange itself was "
     "removed. "
     "And the exchange goes both ways. Life changes the conditions for later life. "
     "The clearest example is the atmosphere: before photosynthesis, Earth's air "
     "contained essentially no free oxygen. Photosynthetic organisms pulled carbon "
     "dioxide out of the atmosphere and released oxygen, and over billions of years "
     "that new atmosphere rewrote which metabolisms were even possible. Oxygen made "
     "new energy-yielding reactions possible, which changed which organisms could "
     "survive, which changed the atmosphere again. Biology edits its own "
     "environment and then has to live in the edited version. "
     "Any description that treats an organism as a sealed object throws away one of "
     "the most characteristic things about it: the fact that a living system "
     "creates, and then depends on, the world it helps build. Because a living "
     "system is open, you cannot understand it by drawing a boundary around it and "
     "listing its internal parts alone. You must also specify what crosses the "
     "boundary: which fluxes enter, which leave, and how they depend on the state "
     "of the system. For a cell, that means glucose and oxygen in, carbon dioxide "
     "and heat out, with rates that depend on the cell's internal state. Those "
     "fluxes are exactly what a model must track. Everything else follows from "
     "getting this boundary right."),

    ("13", "Why living systems need models", "Steady is not static",
     "So a cell maintains its organization by continuous exchange: matter and free "
     "energy flow in, heat and waste flow out. That is fully consistent with the "
     "second law of thermodynamics. The cell is not in equilibrium: equilibrium "
     "means no net flows, no gradients, and ultimately decay. A living cell is in a "
     "steady state: its internal concentrations stay constant because input balances "
     "output, and it exports the entropy it produces to its surroundings. The cell "
     "pays an entropy cost for staying alive, and it pays that cost by exporting "
     "disorder to the world around it. "
     "Notice the language: steady, not static. A constant level means input balances "
     "output, and both fluxes can be large. The balance can hide rapid replacement: "
     "water can pour through a tank while the waterline never moves. A flat viral "
     "load in a patient does not imply slow turnover: the level can be fixed while "
     "virus is produced and cleared at huge rates. The same is true of a cell: "
     "constant metabolite concentrations can hide molecules being made and broken "
     "down every second. "
     "Steady is not static is the theme of this lecture. Whenever you see a "
     "constant biological measurement, ask: what flows in, what flows out, and how "
     "fast is the replacement? The observation constrains the balance, not the size "
     "of the flows. That single question will carry us through the rest of the "
     "course."),

    ("14", "Steady is not static", "The water tank",
     "Here is the central picture. A tank of water with a pipe feeding it and a "
     "pipe draining it. Watch the waterline. It does not move. If the level is all "
     "you can measure, you might conclude that nothing is happening inside. But "
     "that conclusion is wrong. "
     "A constant level is a statement about a balance, not about stillness. Water "
     "can be pouring in and pouring out at exactly the same rate, so the level stays "
     "fixed while the contents are completely replaced. The tank is busy even "
     "though it looks idle. Every molecule of water that is in the tank right now "
     "will be gone within an hour, replaced by new water, and the level will not "
     "have changed. "
     "Keep that picture in mind. It is the intuition behind everything else in this "
     "lecture: a steady biological state is a balance of fluxes, and the balance "
     "tells you nothing about how large those fluxes are. We will meet this picture "
     "again when we turn to HIV, where a flat viral load hid a rapid turnover for "
     "over a decade."),

    ("21", "Steady is not static", "The balance equation",
     "Make it quantitative. In a short time, the change in the stored amount equals "
     "the inflow minus the outflow, multiplied by the interval. Call the stored "
     "amount W, the inflow Q-in, the outflow Q-out, and the interval delta t. Then "
     "delta W equals Q-in minus Q-out, times delta t. If ten units flow in and six "
     "flow out per minute, the stored amount grows by four units per minute. If six "
     "flow in and ten flow out, it shrinks by four. "
     "Divide by the interval, and the rate of change of the amount is the inflow "
     "minus the outflow: W-dot equals Q-in minus Q-out. Set the left side to zero "
     "for the steady state, and you get: Q-in equals Q-out. Two lines of algebra. "
     "And notice what this does and does not say. A steady state constrains the "
     "flows to be equal, and it says nothing at all about how large they are. A "
     "trickle through the tank gives exactly the same level as a torrent. One unit "
     "in and one unit out per hour gives the same level as a thousand in and a "
     "thousand out. The level is a statement about the balance, and nothing more. "
     "To learn the size of the flows, you have to do something else: you have to "
     "disturb the system."),

    ("22", "Steady is not static", "A trickle and a torrent",
     "Two tanks can look identical from the outside: same level, same flat "
     "behavior. Inside, one has a trickle passing through it, and the other a "
     "torrent. The observation alone cannot tell them apart, because a level "
     "constrains the ratio of inflow to outflow, not their size. "
     "To learn the size, perturb the system and watch how fast it returns. Add a "
     "cup of water to the first tank: if the level rushes back, the outflow must be "
     "large. If it creeps back, the outflow is small. The response time reveals the "
     "hidden flow. Fast return means large fluxes; slow return means small ones. "
     "Flat data, plus a controlled disturbance, equals information. "
     "That is why a flat viral load does not imply slow turnover: the level can be "
     "constant while virus is produced and cleared at huge rates. Measure the level "
     "and you know the balance. Measure the response to a perturbation and you know "
     "the rates. This is the inference step: from the visible layer to the hidden "
     "layer, by disturbing the system and listening to how it answers."),

    ("31", "What a physical model is", "Variables, processes, relations",
     "So what does a mathematical model actually contribute? At minimum, three "
     "ingredients. Variables: the quantities we track. Processes: the things that "
     "change them. Relations: how the processes depend on the variables. "
     "Think of a population of bacteria in a flask. The variable is the number of "
     "cells. The processes are cell division and cell death. The relation is how "
     "the division and death rates depend on the number of cells already present -- "
     "for example, division slows as nutrients run out. Write these three things "
     "down, and you have a model. "
     "Write those down as equations, and you commit to assumptions that could be "
     "wrong. That is the discipline. The payoff is consequences you did not put in "
     "by hand: predictions the model forces on you, which you can then compare with "
     "observation. You state an observation, you commit to assumptions, and you "
     "derive a prediction that is not contained in the observation itself. If the "
     "prediction survives a test, the model is useful. It is never proved correct, "
     "because agreement only tells you that the assumptions were good enough for "
     "this question. A model is a bet about what matters, and data are how you "
     "collect on the bet -- or lose it."),

    ("32", "What a physical model is", "Consistency",
     "The first gift is consistency. A verbal story can quietly contradict itself "
     "once two effects pull in opposite directions, and you may not notice until you "
     "write the equations. You can say in words that more food means more bacteria, "
     "and also that waste buildup means fewer bacteria, and both sentences sound "
     "fine on their own. Together, without equations, it is unclear what happens "
     "when both change at once. "
     "Equations make the story precise. Suppose five units per minute flow in and "
     "seven units per minute flow out. Nobody needs a differential equation to see "
     "what happens: the amount falls by two units per minute. But writing it as a "
     "balance forces you to be explicit about signs, units, and which quantity is "
     "conserved. That habit pays off the moment the bookkeeping gets harder. The "
     "equation is not decoration. It is the verbal story, made precise enough that "
     "two people cannot quietly disagree about what it means. Consistency is the "
     "cheapest and most important gift a model gives you."),

    ("41", "What the model gives you", "Prediction",
     "The second gift is prediction. If the water level rises, the pressure at the "
     "bottom rises, the drain speeds up, and the excess shrinks. That chain is a "
     "testable prediction: disturb the tank and watch it come back. "
     "Notice the structure. A disturbance pushes the system away from its level. "
     "The level change feeds back on the drain, and the drain pushes the level back. "
     "That is negative feedback, and it is a prediction you can test with a stopwatch "
     "and a cup of water. "
     "And once you see the mechanism, you can anticipate the response to a change "
     "you have never tried, without solving anything. Make the drain narrower, and "
     "you know the level will settle higher and return more slowly after a "
     "disturbance. A model that only reproduces the data it was fitted to has given "
     "you nothing you did not already have. Prediction is not about matching the "
     "past. It is about saying what happens when you intervene -- before you "
     "intervene."),

    ("42", "What the model gives you", "Intuition",
     "The third gift is intuition. A simple model isolates the dominant mechanism, "
     "so you develop a feeling for where the system is going, what behavior is "
     "plausible, and what would be surprising. With the tank model in your head, you "
     "know immediately that raising the inflow raises the level, and that a wider "
     "drain lowers it. You do not need to solve an equation to see that. "
     "We still make the decisions as humans, so we need simple working pictures of "
     "reality in our heads -- not perfectly quantitative, but good enough to choose "
     "the next experiment or the next treatment. Intuition is what lets you look at "
     "a new observation and say: that fits, or that cannot be right. A model earns "
     "its keep when it changes what you expect to see. The tank picture, for "
     "example, makes it obvious that a constant level can hide a rapid flow -- and "
     "once you see it, you start noticing the same pattern everywhere."),

    ("43", "What the model gives you", "Inference",
     "The fourth gift is inference, and it will carry the examples in this course. "
     "Two tanks can look identical from the outside while inside one has a trickle "
     "and the other a torrent. The level alone cannot tell them apart. But perturb "
     "the system and measure the response time: fast return means large fluxes, "
     "slow return means small ones. "
     "Flat data plus a controlled disturbance equals information about hidden "
     "rates: the response time tells you the size of the fluxes you cannot see "
     "directly. This is inference -- learning about the hidden layer of the system "
     "from observations of the visible layer. In biology, most of what matters is "
     "hidden: reaction rates, interaction strengths, lifetimes of molecules. You "
     "cannot put a meter inside every reaction. So you measure what you can -- "
     "concentrations, sizes, levels -- and you use a model to infer the rest. That "
     "is why inference is the engine of the course, and why the response time to a "
     "perturbation is one of the most useful measurements you can make."),

    ("51", "Choosing the scale", "Molecules to ecosystems",
     "Which scale should you describe? Molecule, cell, population, community, "
     "ecosystem. The right answer is the coarsest description that still keeps the "
     "mechanism controlling what you measure. "
     "Care about binding between two molecules? You need molecular detail: shapes, "
     "charges, how they fit. Care about a total count? You may not need to track "
     "individuals at all -- a density is enough. Care about competition between "
     "species? You need at least two of them, and you need how they affect each "
     "other's growth. Each question dictates its own scale. "
     "Detail is not free: every extra variable must change a conclusion to justify "
     "itself. If adding a variable does not change any conclusion, leave it out. The "
     "art of modelling is knowing what to throw away. A model that keeps everything "
     "keeps nothing, because it cannot be calculated or communicated. Choose the "
     "coarsest scale that answers your question, and add detail only when it changes "
     "the conclusion."),

    ("52", "Choosing the scale", "Space, noise, discreteness",
     "Three questions then decide how much structure you need. First: does space "
     "matter, or is the system well mixed? If you are studying a cell, molecules are "
     "close enough that space usually does not matter. If you are studying a tissue "
     "or a forest, where things happen may be everything. Second: do fluctuations "
     "matter, or is the mean enough? In a large population, the average behavior is "
     "often a fine description. Third: are individuals discrete, or is a density a "
     "fair description? "
     "At small numbers, the third question bites hardest. A population with a "
     "positive average growth rate can still go extinct, because extinction is a "
     "fluctuation, and a mean cannot fluctuate. Ten bacteria in a flask can all die "
     "by chance, even though the average population grows. The mean tells you the "
     "typical trajectory, but not the risk of hitting zero. "
     "Choosing a scale is therefore not a matter of taste. It is a claim about "
     "which effects you are allowed to ignore -- and every such claim can be tested "
     "against data."),

    ("53", "Choosing the scale", "Correlation is not mechanism",
     "Data can also guide you without explaining anything. Searches for ice cream "
     "rise and fall every year with a regularity you can forecast months ahead, and "
     "yet the correlation tells you nothing about why. That is not a failure. A "
     "model can be predictive without being mechanistic, and a mechanism can be "
     "right without being predictive yet. Weather forecasts are often predictive "
     "without a complete mechanism; a good mechanism may still fail to predict "
     "because the data are too noisy. "
     "The danger is confusing the two, and claiming that a fitted seasonal curve "
     "has identified a cause. Ice cream sales correlate with drowning incidents, "
     "but ice cream does not cause drowning -- hot weather causes both. Keep the "
     "question separate from the fit: one tells you what will happen, the other "
     "tells you why. A good model aims for both, but it must know which one it is "
     "delivering, and it must not sell a forecast as an explanation."),

    ("61", "The modelling cycle", "Formulate, solve, compare, revise",
     "Putting it together gives the modelling cycle. Step one: formulate. Choose "
     "variables and write the relations between them. Commit to assumptions. Step "
     "two: solve. Get the consequences, analytically if you can, numerically if you "
     "must. Step three: compare with data. Does the model reproduce what you "
     "measure, and where does it fail? Step four: revise. When the comparison fails, "
     "ask which assumption failed -- not which parameter to tune. Tuning a parameter "
     "to fit the data is cheating yourself; questioning an assumption is how you "
     "learn. Then go around again. "
     "The cycle never proves a model; it eliminates versions of it. Agreement "
     "supports usefulness, and the most informative comparison is not between a "
     "model and data, but between two models that predict different things where "
     "your data are good. That is how modelling advances: not by proving the truth, "
     "but by ruling out what the data contradict. A model survives until it does "
     "not, and then you build a better one."),

    ("62", "The modelling cycle", "Summary",
     "To summarize: living systems are open, they edit their environment, and they "
     "live in steady states that are not static. A model is variables, processes, "
     "and relations, used to derive consequences and test them. Choose the scale "
     "carefully, remember that steady does not mean still, and use the cycle -- "
     "formulate, solve, compare, revise -- rather than trusting a fit that hides "
     "the mechanism. "
     "That is the introduction. The next lecture applies this cycle to a concrete "
     "case: hidden viral turnover in HIV infection, where a flat measurement hid a "
     "rapid flow for over a decade, and where perturbing the system -- treatment -- "
     "revealed the hidden rates. "
     "Further reading: Amir Erez, course notes, chapter zero, pages nine to eleven; "
     "Philip Nelson, Physical Models of Living Systems, chapter two, Physics and "
     "Biology. Thank you for listening."),
]


def synthesize(beat, text):
    wav_path = WORK / f"{beat}.wav"
    subprocess.run(
        [ESPEAK, "-v", "en", "-s", ESPEAK_SPEED, "-w", str(wav_path), text],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if not wav_path.exists():
        raise RuntimeError(f"espeak-ng failed for beat {beat}")
    return wav_path


SILENCE_CACHE = {}


def write_silence(path, duration):
    if duration in SILENCE_CACHE:
        return SILENCE_CACHE[duration]
    sr = 48000
    n_frames = int(round(duration * sr))
    with wave.open(str(path), "w") as wav:
        wav.setnchannels(2)
        wav.setsampwidth(2)
        wav.setframerate(sr)
        wav.writeframes(b"\x00" * (n_frames * 2 * 2))
    SILENCE_CACHE[duration] = path
    return path


def pad_segment(wav_path, lead, tail):
    padded = wav_path.with_name(wav_path.stem + "_padded.wav")
    lead_path = WORK / f"_lead_{LEAD}.wav"
    tail_path = WORK / f"_tail_{TAIL}.wav"
    write_silence(lead_path, LEAD)
    write_silence(tail_path, TAIL)
    list_file = WORK / f"_concat_{wav_path.stem}.txt"
    with list_file.open("w") as fh:
        for item in (lead_path, wav_path, tail_path):
            fh.write(f"file '{item}'\n")
    subprocess.run(
        [FFMPEG, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i",
         str(list_file), "-c:a", "copy", str(padded)],
        check=True,
    )
    return padded


def duration_seconds(path):
    out = subprocess.run(
        [FFPROBE, "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(out.stdout.strip())


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    segments = []
    for beat, chapter, heading, text in BEATS:
        wav = synthesize(beat, text)
        padded = pad_segment(wav, LEAD, TAIL)
        segments.append((beat, chapter, heading, padded))

    timing = {}
    cursor = 0.0
    for beat, chapter, heading, padded in segments:
        dur = duration_seconds(padded)
        start = round(cursor * FPS)
        end = round((cursor + dur) * FPS)
        timing[beat] = {"start": start, "end": end,
                        "chapter": chapter, "heading": heading}
        print(f"[AUDIO] {beat} {chapter} / {heading}: {dur:.2f}s -> frames {start}-{end}")
        cursor += dur

    total_frames = round(cursor * FPS) + round(CLOSING * FPS)
    timing["_total"] = total_frames
    TIMING_JSON.write_text(json.dumps(timing, indent=1))
    print(f"[AUDIO] total narration {cursor:.2f}s, total frames {total_frames}")

    list_file = WORK / "concat.txt"
    with list_file.open("w") as fh:
        for _, _, _, padded in segments:
            fh.write(f"file '{padded}'\n")
    subprocess.run(
        [FFMPEG, "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(list_file),
         "-c:a", "copy", str(OUT)],
        check=True,
    )
    print(f"[AUDIO] wrote {OUT}")


if __name__ == "__main__":
    main()
