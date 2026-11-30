"""Writes upload_meta.json (long video + cut Short C1) with chapters from make.py and the music credits from the mixes.
Run after both renders: python episodes/B-010-pitch-drop/meta.py"""
import json, subprocess, sys
from pathlib import Path
EP = Path(__file__).resolve().parent
PY = sys.executable
chap = subprocess.run([PY, str(EP / "make.py"), "chapters"], capture_output=True, text=True, check=True).stdout.strip()
AI = {"synthetic": False, "reason": "Not realistic: flat 2D cartoon (code-drawn stand-in characters, props and sets), generic prebuilt TTS narrator imitating "
      "no real person, real recorded sound effects and licensed real-instrument music; no realistic people, places or events and no real person shown "
      "saying or doing anything (docs/ai_disclosure.md test, 29 Nov 2026)."}


def credits(d):
    f = d / "audio" / "music_credits.txt"
    return "\n".join(l.strip() for l in f.read_text().splitlines() if l.strip()) if f.exists() else ""


SRC = ("Sources\n"
       "• University of Queensland Physics Museum, \"The Famous Pitch Drop Experiment\"; UQ News explainer (10 Nov 2014) and \"Improbable award for long-term experiment\" (2005)\n"
       "• ABC News, \"University of Queensland's world record pitch drop experiment about to turn 100\" (8 Nov 2026)\n"
       "• Australian Dictionary of Biography, \"Parnell, Thomas (1881–1948)\"; Maclean's (2013) on John Mainstone\n"
       "• APS News, \"Zero Gravity: The Lighter Side of Science\" (Nov 2005, Ig Nobel Prize)\n"
       "• Trinity College Dublin, \"Trinity Scientists Capture Pitch Drop on Camera for First Time\" (2013); Physics World, \"The drop heard round the world\"\n"
       "• Wikipedia, \"Pitch drop experiment\" (drop dates). Where accounts differ (who left the room in 1988, exact viscosity) we say what they agree on.")
long = {
 "title": "This Drop Takes 10 Years to Fall (and Nobody Has Ever Seen It) 💧",
 "description": "This drop of pitch has been falling for over twelve years, and it still hasn't landed. It's part of the world's longest-running "
   "laboratory experiment: nine drops in almost a hundred years, and nobody has ever been in the room when one fell.\n\n"
   "In 1927, physics professor Thomas Parnell poured hot pitch, the black tar-like stuff that shatters under a hammer, into a sealed glass funnel to show "
   "his students it is really a liquid. Then the waiting began: a keeper who watched for three nights and missed it by a shower, a drop that fell during "
   "a quick drink at World Expo 88, a camera beaten by a blackout, an Ig Nobel Prize, and a drop in Dublin that was finally caught on camera. "
   "In 2027 the pitch drop experiment turns 100, and the tenth drop is hanging right now.\n\n"
   "Chapters\n" + chap + "\n\n" + SRC + "\n\nAnimation and sound design: TrueWhys. Sound effects: Freesound (CC0).\n" + credits(EP) +
   "\n\n#science #physics #experiment",
 "tags": ["pitch drop experiment", "pitch drop", "longest running experiment", "world's longest experiment", "slowest experiment",
          "pitch drop live", "tenth drop", "university of queensland pitch drop", "trinity college pitch drop", "is pitch a liquid",
          "viscosity", "ig nobel prize", "physics experiment", "science story", "TrueWhys"],
 "categoryId": "28", "publishAt": "2027-02-12T14:00:00Z", "playlist": "Full Stories", "video": "final/B-010.mp4",
 "pinned_comment": "Be honest: could you sit and watch the pitch drop for one whole weekend? And which slow, strange experiment should we explain next?",
 "ai_disclosure": AI}
(EP / "upload_meta.json").write_text(json.dumps(long, indent=1, ensure_ascii=False))
c1 = EP / "shorts" / "C1-pitch-drop"
m = {"title": "He Waited 52 Years to See One Drop Fall 💧",
     "description": "He stayed up three nights to watch one drop of pitch fall, then went home for a shower and missed it. In 1988 he missed one by a few "
       "minutes, and in 2000 a storm cut the camera's power. The pitch drop experiment, running since 1927.\n\n"
       "Full story: {LONG_URL}\n\nSources: UQ Physics Museum; ABC News (8 Nov 2026); UQ News (2014).\n" + credits(c1) + "\n\n#shorts #science #physics",
     "tags": ["pitch drop experiment", "pitch drop", "john mainstone", "longest running experiment", "slowest experiment", "science story", "TrueWhys"],
     "publishAt": "2027-02-13T13:00:00Z", "categoryId": "28", "playlist": "Shorts", "video": "final/B-010-C1.mp4", "ai_disclosure": AI}
(c1 / "upload_meta.json").write_text(json.dumps(m, indent=1, ensure_ascii=False))
print(chap)
