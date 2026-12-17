"""Apply researched metadata fixes to scheduled videos (snippet only: never touches publishAt, privacy, AI field, playlists).
python3 tools/yt_meta_refresh.py <snapshot.json> <changes_out.json> [--dry]
Rules (owner 15 Dec 2026): 3-5 relevant hashtags (#shorts on Shorts), plus per-video title/tag edits in EDITS below."""
import sys, json, re
sys.path.insert(0, "lib")
from youtube import token, api
GENERIC = {"#didyouknow", "#facts", "#funfacts", "#interestingfacts", "#amazingfacts", "#science", "#sciencefacts",
           "#history", "#historyfacts", "#lifehacks", "#kitchenhacks", "#traveltips", "#cold", "#1950s", "#7", "#6", "#5", "#4", "#3", "#2", "#1"}
EDITS = {
 "zvHTp6BC06E": {"title": "Phantom Vibrations: Why You Feel Your Phone Buzz 📳",
                 "why": "vidIQ: 'phantom vibration syndrome' 14.1k searches/month (+35 %), 'phantom vibration' 32k; old title had no searched phrase; score_title 90 → 91"},
 "MC19B4dK33U": {"add_tags": ["ball drop"], "why": "vidIQ: 'ball drop' 206k searches/month (+58 %), not yet a tag"},
 "NcqUJHj9Sd8": {"chapters_fix": True, "why": "chapter labels '#7 … #1' were read by YouTube as hashtags; changed to 'No. 7 … No. 1'"},
}
# 17 Dec 2026 (owner: new thumbnail format + improved title per long; research/thumbnail_tests.md). vidIQ had 0 credits:
# based on the 15 Dec vidIQ file + each episode's seo.md YouTube-autocomplete data. Run with the 2026-12-17_longs snapshot.
EDITS_1217 = {
 "NcqUJHj9Sd8": {"title": "Accidental Inventions: 7 Everyday Things Made by Mistake",
                 "why": "YouTube autocomplete tops: 'accidental inventions', 'inventions made by mistake'; searched phrase now first"},
 "XD-bFzgixPw": {"title": "Airplane Secrets: Why the Lights Dim When You Land ✈️",
                 "why": "autocomplete: 'airplane secrets', 'why planes dim lights'; searched phrase first, title no longer starts with 'Why'"},
 "bWbn2fX5fPs": {"title": "The Pitch Drop Experiment: One Drop Every Decade",
                 "why": "searched phrase 'pitch drop experiment' moved from the end to the front; 9 drops 1938-2014 ≈ one per decade (honest)"},
}
if "--1217" in sys.argv:
    EDITS = EDITS_1217
def pick(tags, short):
    seen, out = set(), []
    for t in tags:
        tl = t.lower()
        if tl in seen or tl == "#shorts" or tl in GENERIC: continue
        seen.add(tl); out.append(t)
    n = 3 if short else 4
    keep = out[:n]
    if len(keep) < 3:  # top up with the best generic ones so there are at least 3 relevant tags
        keep += [t for t in tags if t.lower() in ("#science", "#sciencefacts", "#history", "#historyfacts") and t not in keep][:3 - len(keep)]
    return (["#shorts"] if short else []) + keep
def main(snap, out, dry=False):
    d = json.load(open(snap)); tok, _ = token(); log = []
    for v in d["videos"]:
        sn = dict(v["snippet"]); vid = v["id"]; e = EDITS.get(vid, {})
        short = not re.search(r"PT\d+M", v["duration"]) or v["duration"] in ("PT1M", "PT1M0S")
        desc = sn["description"]
        if e.get("chapters_fix"):
            desc = re.sub(r"^(\d+:\d\d) #(\d) ", r"\1 No. \2 ", desc, flags=re.M)
        lines = desc.rstrip().split("\n")
        last = lines[-1]
        old_h = re.findall(r"#\w+", last) if last.strip().startswith("#") else []
        new_h = pick(old_h, short) if old_h else []
        if old_h: lines[-1] = " ".join(new_h)
        new_desc = "\n".join(lines)
        new = {"title": e.get("title", sn["title"]), "description": new_desc,
               "tags": (sn.get("tags") or []) + [t for t in e.get("add_tags", []) if t not in (sn.get("tags") or [])],
               "categoryId": sn["categoryId"]}
        for k in ("defaultLanguage", "defaultAudioLanguage"):
            if sn.get(k): new[k] = sn[k]
        changed = {k: [sn.get(k), new[k]] for k in ("title", "tags") if sn.get(k) != new[k]}
        if new_desc != sn["description"]: changed["hashtags"] = [old_h, new_h] if old_h != new_h else "chapters"
        if not changed: continue
        rec = {"id": vid, "publishAt": v["status"].get("publishAt"), "changed": changed, "why": e.get("why", "hashtags trimmed to 3-5 relevant (owner rule 15 Dec)")}
        if not dry:
            st, _, b = api("PUT", "https://www.googleapis.com/youtube/v3/videos?part=snippet", tok, {"id": vid, "snippet": new})
            got = json.loads(b)["snippet"]; rec["ok"] = got["title"] == new["title"] and got["description"] == new["description"]
        log.append(rec); print(vid, rec.get("ok"), list(changed))
    json.dump(log, open(out, "w"), indent=1, ensure_ascii=False)
if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], "--dry" in sys.argv)
