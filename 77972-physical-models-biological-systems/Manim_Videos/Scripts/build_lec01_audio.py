"""Build the narration track and timing table for Lec01_Introduction_and_Modelling_Cycle.py

77972 -- Physical Models of Biological Systems, Lecture 1 (13 October 2026).
Chapters 0-1 of the course notes: why model, what a model gives, choosing a
scale, the leaky container, and the two-population HIV turnover model.

Synthesises one clip per animation beat with edge-tts, pads each clip with a
short pause, concatenates them, and writes ``lec01_timing.json``: the frame
boundaries of every beat on the 30 fps render clock.  Run from this folder:

    /home/eran/.cache/opencode/tmp/ttsvenv/bin/python build_lec01_audio.py
"""

import asyncio
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK = HERE / "media" / "lec01_audio"
OUT = WORK / "narration.wav"
TIMING_JSON = HERE / "lec01_timing.json"
FPS = 30
VOICE = "en-US-AndrewNeural"
RATE = "-4%"
LEAD = 0.30          # silence before each beat
TAIL = 0.45          # silence after each beat
CLOSING = 1.60       # extra room after the last beat

# (beat id, chapter, on-screen heading, narration)
BEATS = [
    ("11", "Why model living systems?", "A level can hide a flow",
     "Start with something almost too simple to call a model. Here is a tank of water, with a pipe "
     "feeding it and a pipe draining it. Watch the waterline. It does not move. If the level is all you "
     "can measure, you might conclude that nothing is happening inside. But that conclusion is wrong, and "
     "the reason is instructive: a constant level is a statement about a balance, not about stillness. "
     "Water can be pouring in and pouring out at exactly the same rate. The level stays fixed while the "
     "contents are completely replaced. Keep that picture in mind, because the central example of this "
     "lecture is a virus population that looks just as flat, and is just as busy."),
    ("12", "Why model living systems?", "Life changes its surroundings",
     "Living systems are never closed. Photosynthetic life, over billions of years, pulled carbon dioxide "
     "out of the atmosphere and released oxygen, and in doing so rewrote the conditions for everything that "
     "came afterwards. That arrow is not a metaphor: the presence of oxygen changed which metabolisms were "
     "possible, which changed the biosphere, which changed the atmosphere again. Biology is a system that "
     "edits its own environment and then has to live in the edited version. Any description that treats an "
     "organism as a sealed object therefore starts by throwing away one of the most characteristic things "
     "about it."),
    ("13", "Why model living systems?", "A cell is an open system",
     "So take the smallest living unit and draw a box around it. Matter and free energy flow in; heat and "
     "waste flow out. The cell maintains its internal organisation not by avoiding change, but by "
     "continuously exchanging with its surroundings. That is entirely consistent with the second law of "
     "thermodynamics: the cell is not in equilibrium, it is in a steady state, and it exports the entropy it "
     "generates. Notice the language: steady, not static. The internal concentrations can be constant while "
     "every molecule in them is being replaced. This is the theme of the lecture, and it is why a flat "
     "measurement is never the end of the story."),

    ("21", "What mathematical models give us", "From assumptions to consequences",
     "Now, what does a mathematical model actually add? At minimum, three things: variables, the processes "
     "that change them, and relations between those processes. Write those down and you get something a "
     "verbal argument cannot give you: consequences you did not put in by hand. That is the discipline. You "
     "state an observation, you commit to assumptions that could be wrong, and then you derive a prediction "
     "that is not contained in the observation itself. If the prediction survives a test, the model is "
     "useful. It is never proved correct, because agreement only tells you that the assumptions were good "
     "enough for this question."),
    ("22", "What mathematical models give us", "Consistency",
     "Here is consistency in its simplest form. Suppose five units per minute flow in and seven units per "
     "minute flow out. Nobody needs a differential equation to see what happens: the amount falls by two "
     "units per minute. But writing it as a balance forces you to be explicit about signs, units, and which "
     "quantity is conserved, and that habit pays off the moment the bookkeeping gets harder. The equation is "
     "not decoration. It is the verbal story, made precise enough that two people cannot quietly disagree "
     "about what it means."),
    ("23", "What mathematical models give us", "Prediction and intuition",
     "Prediction works the same way. If the level rises, the pressure at the bottom rises, so the drain "
     "speeds up, so the excess shrinks. That chain is a prediction you can test: disturb the tank and watch "
     "how it comes back. And it is also intuition, in the sense that matters for a physicist. Once you see "
     "the mechanism, you can anticipate the response to a change you have never tried, without solving "
     "anything. A model that only reproduces the data it was fitted to has given you nothing you did not "
     "already have."),
    ("24", "What mathematical models give us", "Inference",
     "The fourth gift is inference, and it is the one that will carry the rest of the lecture. Here are two "
     "tanks. From the outside they look identical: same level, same flat behaviour. Inside, one has a "
     "trickle passing through it and the other has a torrent. The observation alone cannot tell them apart, "
     "because a level constrains the ratio of inflow to outflow, not their size. To learn the size, you must "
     "perturb the system and watch how fast it returns. Then the response time reveals the hidden rate. "
     "Flat data plus a controlled disturbance equals information."),

    ("31", "Choosing a scale and testing a model", "Choose the level of description",
     "Which scale should you choose? A molecule, a cell, a population, a community, an ecosystem. The right "
     "answer is the coarsest description that still keeps the mechanism controlling what you measure. If you "
     "care about binding, you need molecular detail. If you care about a total count, you may not. If you "
     "care about competition between species, you need at least two of them. Detail is not free: every extra "
     "variable has to be justified by a conclusion that changes when you include it."),
    ("32", "Choosing a scale and testing a model", "Space, noise, and individuals",
     "Three questions decide how much structure you need. Does space matter, or is the system well mixed? Do "
     "fluctuations matter, or is the mean enough? Are individuals discrete, or is a density a fair "
     "description? At small numbers the third question bites hardest: a population with a positive average "
     "growth rate can still go extinct, because extinction is a fluctuation, and a mean cannot fluctuate. "
     "Choosing a scale is therefore not a matter of taste. It is a claim about which of these effects you "
     "are allowed to ignore."),
    ("33", "Choosing a scale and testing a model", "A pattern can forecast",
     "Data can also guide you without explaining anything. Searches for ice cream rise and fall every year "
     "with a regularity you can forecast months ahead, and yet the correlation tells you nothing about why. "
     "That is not a failure. A model can be predictive without being mechanistic, and a mechanism can be "
     "right without being predictive yet. The danger is confusing the two, and claiming that a fitted "
     "seasonal curve has identified a cause. Keep the question separate from the fit."),
    ("34", "Choosing a scale and testing a model", "The modelling cycle",
     "Putting it together gives the modelling cycle. Formulate: choose variables and write the relations. "
     "Solve: get consequences, analytically if you can, numerically if you must. Compare with data. Revise: "
     "when the comparison fails, ask which assumption failed, not which parameter to tune. Then go around "
     "again. The cycle never proves a model; it eliminates versions of it. And the most informative "
     "comparison is not between a model and data, but between two models that predict different things "
     "where your data are good."),

    ("41", "The leaky container", "Conservation and steady state",
     "Now make the tank quantitative. In a short time, the change in the amount of water equals the inflow "
     "minus the outflow, times the interval. Divide by the interval and you have a rate equation: the rate "
     "of change is the difference of two flows. Set the left side to zero and you get the steady state: "
     "inflow equals outflow. Two lines of algebra, and the first half of the lecture's puzzle is already "
     "visible. A steady state is a condition on the flows, and it says nothing at all about their "
     "magnitude."),
    ("42", "The leaky container", "Why flow depends on the level",
     "Why should the outflow depend on the level? Because the pressure at the bottom of the tank exceeds the "
     "pressure at the top by the weight of the column of water above it: rho g h. If the drain conducts in "
     "proportion to that pressure difference, then the outflow is proportional to the height. And the volume "
     "is the cross-sectional area times the height, so the outflow is proportional to the volume, with a "
     "constant kappa that has units of inverse time. This is the crucial structural step: a physical "
     "argument turns a vague statement about draining into a linear relation between flow and amount."),
    ("43", "The leaky container", "Solving for the relaxation",
     "Substitute that into the balance. The rate of change of the volume is the inflow minus kappa times the "
     "volume. The steady volume is inflow over kappa. Now define the deviation from steady: u equals W minus "
     "W star. The constant cancels and you are left with u dot equals minus kappa u, so the deviation decays. "
     "Separate variables, integrate, and the logarithm of the relative deviation is minus kappa t. "
     "Exponentiating gives the solution: the volume relaxes exponentially towards the steady value, with a "
     "time constant of one over kappa, whatever the initial condition was."),
    ("44", "The leaky container", "Same level, different timescale",
     "Plot it in natural units and the message is immediate. Measure time in units of one over kappa and "
     "volume in units of W star. A tank starting above its steady level decays down; a tank starting below "
     "climbs up. Both curves are the same function, reflected. The steady value tells you where the system "
     "ends up; the rate constant tells you how fast it gets there, and the two are independent pieces of "
     "information. Concretely, an inflow of two millilitres per minute and a steady volume of twenty "
     "millilitres give a time constant of ten minutes. Same level, very different turnover."),

    ("51", "A perturbation reveals HIV turnover", "The untreated plateau",
     "Now the biological case. This is a schematic viral load after infection. It spikes, then settles onto "
     "an approximate plateau that can last for years. Clinically that plateau looks like a truce: the virus "
     "is present but not growing. The natural reading is that production is slow, or that the immune system "
     "has pushed the virus into dormancy. Both readings are wrong. When a potent drug blocks new infections, "
     "the measured viral RNA falls by roughly a hundredfold within seven to ten days. A slow process cannot "
     "disappear that fast. Something in that plateau was turning over quickly."),
    ("52", "A perturbation reveals HIV turnover", "What the intervention changes",
     "To see what the drug does and does not touch, follow the viral life cycle. The virus carries RNA, "
     "reverse-transcribes it into DNA, and that DNA becomes the template for new RNA and new proteins. "
     "Protease then cuts the proteins so that the new particle can mature. Blocking new infections stops the "
     "amplification step: no new cells become infected. But cells that are already infected keep transcribing "
     "and keep releasing particles. So the drug does not switch the source off. It only prevents the source "
     "from renewing itself. Everything that follows rests on that distinction."),
    ("53", "A perturbation reveals HIV turnover", "What the assay counts",
     "There is also a measurement problem. The assay reports RNA copies per millilitre, which is a "
     "concentration, not a count. To turn it into a number of particles you multiply by an effective volume, "
     "and the result is proportional to the number of particles in the compartment. That matters because the "
     "model tracks numbers, and the data track densities. As long as the volume is fixed, the two move "
     "together, and the proportionality constant drops out of ratios. Be explicit about it, though: a hidden "
     "proportionality is exactly the kind of assumption that quietly fails when the compartment changes."),
    ("54", "A perturbation reveals HIV turnover", "Selection and rebound",
     "Two more observations complete the picture. First, the decline is not instantaneous and it is not "
     "single-exponential: there is a shoulder, then a fall. Second, if treatment is interrupted, the load "
     "rebounds, driven by lineages that were never fully suppressed. Resistance makes that concrete: if a "
     "lineage survives the drug independently of another, the chance that both survive is the product of the "
     "separate chances, so rare events compound. The model we are about to build is deliberately minimal, but "
     "it has to reproduce the shoulder, the fall, and the fact that the source is still running."),

    ("61", "Build and solve the two-population model", "Two populations, three flows",
     "Here is the minimal model. Two populations: infected cells, N I, and free virus particles, N V. "
     "Infected cells produce particles at rate gamma N I. Infected cells die at rate k I N I, and particles "
     "are cleared at rate k V N V. Blocking new infections removes the arrow from particles back to cells, "
     "which is exactly what the crossed-out feedback says. That is the whole model: two variables, three "
     "flows, no spatial structure, no immune response, no mutation. Everything quantitative from here follows "
     "from these three arrows."),
    ("62", "Build and solve the two-population model", "The source runs down",
     "Solve the easy equation first. With no new infections, the infected-cell population decays "
     "exponentially, at its own rate k I. So production of virus is not constant: it is a source that runs "
     "down. At the moment of treatment the system was at steady state, so production balanced clearance, "
     "which gives beta equals gamma N I zero, which equals k V N V zero. The viral equation is then a "
     "decaying source minus a clearance term. Notice the initial condition: at time zero the two terms "
     "cancel exactly, so the viral load starts flat. That flat start is the shoulder we saw in the data."),
    ("63", "Build and solve the two-population model", "Make the left side a product",
     "To solve the inhomogeneous equation, use an integrating factor. Multiply the equation by mu and ask "
     "when the left side becomes a perfect derivative of mu times N V. The answer requires mu dot equals k V "
     "mu, so mu is the exponential of k V t. The equation then reads: the derivative of e to the k V t times "
     "N V equals beta times e to the k V minus k I, all times t. The right side is now a single exponential, "
     "and a single exponential is something we can integrate without guessing."),
    ("64", "Build and solve the two-population model", "Integrate and apply the initial condition",
     "Integrate both sides from zero to t. The left side is a total derivative, so it collapses to the value "
     "at t minus the value at zero. The right side is an integral of an exponential, which you can do in your "
     "head. Rearranging gives the viral load as the sum of two terms: the initial particles decaying away at "
     "rate k V, and the production term, which is the difference of two exponentials divided by the "
     "difference of the rates. Dividing by the initial load gives a normalized curve that depends only on the "
     "ratio of the two rates and on time measured in units of either one."),
    ("65", "Build and solve the two-population model", "The equal-rate limit",
     "The formula has a removable singularity when the two rates are equal, and the limit is worth doing "
     "because it is the case where the shoulder is most visible. Set k I equal to k V equal to k. The "
     "integrating factor becomes e to the k t, and the right side becomes a constant, beta. Integrating gives "
     "e to the k t times N V minus N V zero equals beta t. Dividing through gives one plus k t, times e to "
     "the minus k t. That curve starts flat, rises to a maximum, and then decays. Even when production and "
     "clearance are equally fast, the plateau can hide enormous turnover."),

    ("71", "Read the curve and revise the model", "Why the curve starts flat",
     "Now read the curve. Near time zero both exponentials are close to one, and their difference is small, "
     "so the normalized load stays near one: flat. The first derivative vanishes at the start, by "
     "construction, since production balances clearance. The second derivative is negative and equal to "
     "minus k I k V. So the initial curvature measures the product of the two rates. That is the geometric "
     "content of the shoulder: the curve is not falling because the two rates are fighting each other, and "
     "only after the faster process has decayed does the slower one take over."),
    ("72", "Read the curve and revise the model", "The slow process sets the tail",
     "On a logarithmic axis the structure becomes a straight line. Whatever the rates, the late tail is "
     "governed by the slower of the two processes, so the slope of the log plot tends to minus the minimum of "
     "k I and k V. The time constant is one over that rate, and the half-life is the natural logarithm of two "
     "divided by it. This is the practical payoff: the slope of a decay curve, measured in days, is a rate "
     "constant in inverse days. You do not need to know which population is which in order to read a rate "
     "off the tail."),
    ("73", "Read the curve and revise the model", "One curve, two assignments",
     "And here is the caution. Take k I equal to one per day and k V equal to two per day. Compute the "
     "normalized load at one day: it comes out to about zero point six. Now swap the two rates. The "
     "normalized curve is identical, because the formula is symmetric under exchanging them. The same data "
     "are consistent with a fast infected-cell turnover and a slow clearance, or the reverse. One curve "
     "cannot tell you which. To break the degeneracy you need a second, independent observable, for instance "
     "a direct measurement of free virus clearance. This is what identifiability means in practice."),
    ("74", "Read the curve and revise the model", "How the model meets the data",
     "Finally, compare with data honestly. Plot the model curve, overlay the observations, and look at the "
     "residuals, the differences between measured and predicted. A good fit is not a scatter of residuals: "
     "it is residuals with no structure. Here the shoulder is captured but the tail is too shallow, which "
     "tells you that a process is missing, not that a parameter is slightly off. That is the revision step of "
     "the cycle, and it is where the model earns its keep. Formulate, solve, compare, revise. Agreement "
     "supports usefulness; disagreement tells you where to look next."),
]


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(path)],
        check=True, capture_output=True, text=True).stdout
    return float(out.strip())


async def synth(text, path):
    import edge_tts

    for attempt in range(4):
        try:
            await edge_tts.Communicate(text, VOICE, rate=RATE).save(str(path))
            if path.stat().st_size > 2000:
                return
        except Exception as error:      # transient service errors
            print(f"  retry {attempt + 1}: {type(error).__name__}", flush=True)
        await asyncio.sleep(1.5)
    raise RuntimeError(f"TTS failed for {path.name}")


async def main():
    WORK.mkdir(parents=True, exist_ok=True)
    clips, durations = [], []
    for beat, _chapter, _heading, text in BEATS:
        raw = WORK / f"{beat}.mp3"
        if not raw.exists() or raw.stat().st_size < 2000:
            await synth(text, raw)
        wav = WORK / f"{beat}.wav"
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", str(raw),
             "-af", f"adelay={int(LEAD * 1000)}|{int(LEAD * 1000)},apad=pad_dur={TAIL}",
             "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(wav)],
            check=True)
        clips.append(wav)
        durations.append(probe(wav))
        print(f"[TTS] {beat} {durations[-1]:.2f}s", flush=True)

    # Concatenate; add closing room so the last frame is never cut mid-word.
    listing = WORK / "concat.txt"
    listing.write_text("".join(f"file '{p}'\n" for p in clips))
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", str(listing), "-af", f"apad=pad_dur={CLOSING}",
         "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(OUT)],
        check=True)

    timing, cursor = {}, 0.0
    for (beat, chapter, heading, _text), seconds in zip(BEATS, durations):
        start = round(cursor * FPS)
        cursor += seconds
        end = round(cursor * FPS)
        timing[beat] = {"start": start, "end": end, "chapter": chapter, "heading": heading}
    total = probe(OUT)
    print(f"[TTS] audio {total:.2f}s, last frame {cursor:.3f}s, "
          f"gap {total - cursor:+.3f}s", flush=True)
    TIMING_JSON.write_text(json.dumps(timing, indent=1) + "\n")
    print(f"[TTS] wrote {TIMING_JSON}", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
