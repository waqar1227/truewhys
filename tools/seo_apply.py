"""Apply researched SEO metadata (title, description lead, tags, hashtags) to uploaded videos. Owner 6 Dec 2026.

python tools/seo_apply.py <spec.json>            -> dry run (1 quota unit): prints old vs new
python tools/seo_apply.py <spec.json> --apply    -> videos.update part=snippet (~50 units each), then writes per-video seo.md,
                                                    upload_meta.json (title/description/tags) and uploaded.json (title)
Spec: list of {"id", "dir", "research": "<main phrase>", "title": new title or null (keep),
               "lead": first line(s) put in front of the description or null, "replace_first": true to replace the first paragraph,
               "tags": [15-25], "hashtags": ["#shorts", ...6-10], "category_note": "..."}
Only title/description/tags change: categoryId, language, privacy, publishAt and the AI field (status) are untouched.
Done ids are logged in research/seo_cache/updated.json and never updated twice (unless --again).
"""
import sys, json, re, datetime
from pathlib import Path
sys.path.insert(0, "lib")
from youtube import token, api

G = "https://www.googleapis.com/youtube/v3/"
ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / "research" / "seo_cache" / "updated.json"
BANNED = re.compile(r"zack ?d|rick'?s ?clips|ink ?explainer|\bAI\b|artificial intelligence", re.I)


def new_description(old, e):
    paras = old.rstrip().split("\n\n")
    # drop trailing hashtag-only lines (the new hashtag line replaces them)
    while paras:
        lines = paras[-1].split("\n")
        while lines and lines[-1].strip() and all(w.startswith("#") for w in lines[-1].split()):
            lines.pop()
        if any(l.strip() for l in lines):
            paras[-1] = "\n".join(lines).rstrip(); break
        paras.pop()
    if e.get("lead"):
        if e.get("replace_first"):
            paras[0] = e["lead"]
        else:
            paras[0] = e["lead"] + " " + paras[0]
    return ("\n\n".join(paras) + "\n\n" + " ".join(e["hashtags"])).strip()


def check(e, title, desc):
    errs = []
    if len(title) > 60 and not e.get("long_ok"):
        errs.append(f"title {len(title)} chars > 60")
    if not 15 <= len(e["tags"]) <= 25:
        errs.append(f"{len(e['tags'])} tags (need 15-25)")
    n = sum(len(t) + (2 if " " in t else 0) for t in e["tags"]) + len(e["tags"]) - 1  # YouTube counts quotes round multi-word tags
    if n > 495:
        errs.append(f"tags {n} chars (YouTube limit 500)")
    if not 6 <= len(e["hashtags"]) <= 15:
        errs.append(f"{len(e['hashtags'])} hashtags (need 6-15)")
    if len(desc) > 5000:
        errs.append("description > 5000")
    for t in [title, desc, " ".join(e["tags"])]:
        if BANNED.search(t.replace("Kevin MacLeod", "")):
            errs.append("banned word (creator name / AI): " + BANNED.search(t).group(0))
    return errs


def seo_md(e, sn, title, desc, research):
    k = research or {}
    hs = ", ".join(f"#{h['tag']} ({h['used_by_top']} of top 25, {int(h['videos_on_tag']):,} videos)" if h.get("videos_on_tag") else f"#{h['tag']}"
                   for h in k.get("hashtags", [])[:10])
    cats = k.get("categories", {})
    return f"""# SEO — {title}
Video {e['id']} · updated {datetime.date.today()} (owner 6 Dec 2026: keyword + hashtag research on every video) · tool: tools/seo_research.py "{e['research']}"

## Research ({k.get('date', '?')})
- Sources: {'; '.join(k.get('sources', []))}
- Top keywords: {'; '.join(x[0] for x in k.get('keywords', [])[:20])}
- YouTube autocomplete: {'; '.join(k.get('youtube_autocomplete', [])[:15])}
- Google autocomplete: {'; '.join(k.get('google_autocomplete', [])[:8])}
- Top videos (most viewed, last 12 months): {' | '.join(f"{v['title'][:55]} ({v['views']:,})" for v in k.get('top_videos', [])[:5])}
- Hashtags seen in top results: {hs}
- Category of top results: {cats.get('all_top')} · 1M+ views: {cats.get('million_plus')}
- Our category: {sn['categoryId']} (kept). {e.get('category_note', '')}

## Old → new
- Title: "{sn['title']}" → "{title}"
- Tags old ({len(sn.get('tags', []))}): {', '.join(sn.get('tags', []))}
- Tags new ({len(e['tags'])}): {', '.join(e['tags'])}
- Hashtags new: {' '.join(e['hashtags'])}
- Description first 2 lines new: {' / '.join(desc.split(chr(10))[:2])[:400]}
"""


def main(spec, apply=False, again=False):
    S = json.loads(Path(spec).read_text())
    done = json.loads(LOG.read_text()) if LOG.exists() else {}
    todo = [e for e in S if again or e["id"] not in done]
    if not todo:
        print("nothing to do"); return
    tok, _ = token()
    live = {}
    for i in range(0, len(todo), 50):
        _, _, b = api("GET", G + "videos?part=snippet&id=" + ",".join(e["id"] for e in todo[i:i + 50]), tok)
        live.update({v["id"]: v["snippet"] for v in json.loads(b)["items"]})
    bad = 0
    for e in todo:
        sn = live.get(e["id"])
        if not sn:
            print("MISSING", e["id"]); bad += 1; continue
        title = e.get("title") or sn["title"]
        desc = new_description(sn["description"], e)
        errs = check(e, title, desc)
        print(f"\n== {e['id']} {e['dir']}\n  title: {sn['title']!r} -> {title!r} ({len(title)})\n  lead: {desc.splitlines()[0][:160]}"
              f"\n  tags {len(sn.get('tags', []))} -> {len(e['tags'])} | hashtags: {' '.join(e['hashtags'])}")
        if errs:
            print("  ERRORS:", errs); bad += 1; continue
        if not apply:
            continue
        body = {"id": e["id"], "snippet": {"title": title, "description": desc, "tags": e["tags"], "categoryId": sn["categoryId"],
                                           "defaultLanguage": sn.get("defaultLanguage", "en"),
                                           "defaultAudioLanguage": sn.get("defaultAudioLanguage", "en")}}
        try:
            _, _, r = api("PUT", G + "videos?part=snippet", tok, body)
        except Exception as ex:
            msg = ex.read().decode()[:300] if hasattr(ex, "read") else str(ex)
            print("  FAILED", msg)
            if "quotaExceeded" in msg:
                print("QUOTA EXCEEDED: list the rest under AFTER YOUTUBE QUOTA RESET in STATUS.md"); break
            bad += 1; continue
        got = json.loads(r)["snippet"]
        ok = got["title"] == title and sorted(got.get("tags", [])) == sorted(e["tags"])  # YouTube sorts tags
        print("  UPDATED" if ok else "  UPDATED (check: live differs)")
        d = ROOT / e["dir"]
        rs = ROOT / "research" / "seo_cache" / (re.sub(r"[^a-z0-9]+", "-", e["research"].lower()).strip("-")[:60] + ".json")
        research = json.loads(rs.read_text()) if rs.exists() else None
        (d / "seo.md").write_text(seo_md(e, sn, title, desc, research))
        mp = d / "upload_meta.json"
        if mp.exists():
            m = json.loads(mp.read_text())
            m.update({"title": title, "description": desc, "tags": e["tags"]})
            mp.write_text(json.dumps(m, indent=1, ensure_ascii=False))
        up = d / "uploaded.json"
        if up.exists():
            u = json.loads(up.read_text()); u["title"] = title; up.write_text(json.dumps(u, indent=1, ensure_ascii=False))
        done[e["id"]] = {"date": datetime.date.today().isoformat(), "dir": e["dir"], "old_title": sn["title"], "title": title}
        LOG.write_text(json.dumps(done, indent=1, ensure_ascii=False))
    print(f"\n{len(todo) - bad} ok, {bad} with problems" + ("" if apply else " (dry run)"))


if __name__ == "__main__":
    main(sys.argv[1], "--apply" in sys.argv, "--again" in sys.argv)
