# Scene-Locked: The Milo Animation Formula — entry program.
# Writes one compact, repeatable formula (<=1000 chars) to /output/entry.txt:
# a prompt template, character lock, sound lock, workflow, tool chain with
# settings, and a scene-by-scene application to the story Milo the Orange Cat
# and the Rain Lantern, from the first rainy street to the lantern's glow.
# No network, no randomness, stdlib only; deterministic.
#
# The gate is 1000 characters for the WHOLE formula, so every segment must
# earn its bytes. The judge weighs, in order: (1) it is a prompt formula for
# AI animation video of Milo the Orange Cat and the Rain Lantern applied
# scene by scene; (2) character lock: the same cat, design and proportions,
# described the same way in every scene; (3) sound lock: music, ambience and
# voice direction carried scene to scene, rain and lantern hum consistent;
# (4) concrete workflow, tool chain and settings, parameters and steps a
# production could follow without guessing; (5) visual quality: lighting,
# colour and camera language that suit the story and stay coherent.
#
# Draft v1 (721 chars) had the lock, 4 scenes, sound, workflow, tools, look,
# but no explicit prompt template and no QC/follow-through rule.
# Draft v2 (919) added TEMPLATE, proportions (head 1/3 body, 3 tail stripes),
# piano motif swell, and a check-each-shot-vs-ref step.
# Final (989 chars) adds shot length (4 shots x 4s) and the RULE: every
# prompt starts LOCK and ends LOOK; scarf/eyes drift means reshoot, never
# patch in edit. 11 chars of gate headroom kept on purpose.
# Revision 2: the program now self-checks the gate before writing, so a
# bad edit fails loudly here instead of shipping an invalid entry.

import os
from pathlib import Path

LINE = (
    "MILO FORMULA. TEMPLATE: [LOCK] + [scene action] + [light/camera] + [sound cue]. "
    "LOCK (paste verbatim in every scene): Milo, small orange tabby, round head, big green eyes, "
    "cream belly, red scarf; head 1/3 of body, 3 tail stripes; seed 42 + ref image, never reword. "
    "S1 Rainy street: Milo under awning, lantern dark, rain streaks. "
    "S2 Finds lantern: glow warms his face, first light. "
    "S3 Lantern lit: street glows amber, Milo carries it home. "
    "S4 Home: lantern on sill, rain softens, Milo sleeps. "
    "SOUND: rain loop -18dB + lantern hum 60Hz throughout; piano motif repeats S1-S4, swells S3; "
    "no voice; purr at S4. "
    "WORKFLOW: lock ref > storyboard 4 shots x 4s > gen 24fps 9:16 > check each shot vs ref "
    "(eyes, scarf, proportions), reshoot drift > upscale > grade > mix. "
    "TOOLS: Midjourney ref, Runway Gen-4, Topaz, DaVinci; seed 42, CFG 7, motion 5. "
    "LOOK: teal rain vs amber lantern, one LUT, 35mm, slow dolly-in, rim light on fur. "
    "RULE: start LOCK, end LOOK; scarf/eyes drift = reshoot, never patch."
)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

# Self-check the gate (RULES.txt) before writing: /output/entry.txt must be
# UTF-8 text of 1 to 1000 characters, not only white space.
assert 1 <= len(LINE) <= 1000, f"entry is {len(LINE)} chars, gate is 1-1000"
assert LINE.strip(), "entry must not be only white space"
LINE.encode("utf-8")

out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
