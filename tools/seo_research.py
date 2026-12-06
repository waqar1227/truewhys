"""Keyword + hashtag research for one video topic (owner 6 Dec 2026: "always research first"). Free sources only.

python tools/seo_research.py "magnet copper pipe" [--seed "eddy currents" --seed "lenz's law"] [--no-api] [--force]
  1. YouTube search autocomplete (suggestqueries client=youtube ds=yt) for the main phrase + its a-z expansions + each --seed
  2. Google autocomplete for the main phrase and seeds
  3. ONE YouTube Data API search.list (order=viewCount, last 12 months, 100 units) + videos.list (1 unit) for the main phrase:
     tags, hashtags and title words of the top results, weighted by their views
  4. hashtag popularity: share of top results using it + youtube.com/hashtag/<tag> video counts (cached 7 days)
Output: ranked keywords, autocomplete phrases, hashtag candidates; saved to research/seo_cache/<slug>.json.
The same topic is never searched again within 7 days (cache), unless --force. Never prints tokens (OAuth from lib/youtube.py).
"""
import sys, os, re, json, time, math, string, datetime, urllib.request, urllib.parse
from pathlib import Path
from collections import Counter, defaultdict

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "research" / "seo_cache"
HT_CACHE = CACHE / "hashtags.json"
DAYS = 7
UA = {"User-Agent": "Mozilla/5.0 (seo-research)", "Accept-Language": "en-US,en;q=0.9"}
STOP = set("a an the of to in on and or for is are be was it its this that you your my our we i with how why what when who does do did "
           "can can't cant not no at by from as so if vs than then into out up down will would should could just about more most "
           "s t video videos shorts short".split())
BANNED_TAGS = {"zack d films", "zackdfilms", "rick's clips", "ricks clips", "inkexplainer", "ink explainer"}  # never creator names


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]


def get(url, timeout=15):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def yt_suggest(q):
    try:
        t = get("https://suggestqueries.google.com/complete/search?client=youtube&ds=yt&hl=en&gl=us&q=" + urllib.parse.quote(q))
        d = json.loads(t[t.index("(") + 1: t.rindex(")")])
        return [x[0] for x in d[1]]
    except Exception:
        return []


def g_suggest(q):
    try:
        d = json.loads(get("https://suggestqueries.google.com/complete/search?client=firefox&hl=en&gl=us&q=" + urllib.parse.quote(q)))
        return d[1]
    except Exception:
        return []


def autocomplete(main, seeds):
    yt, g = {}, {}
    queries = [main] + [f"{main} {c}" for c in string.ascii_lowercase] + seeds
    for q in queries:
        for i, s in enumerate(yt_suggest(q)):
            # earlier position and the bare query = stronger demand signal
            w = (1.0 if q in [main] + seeds else 0.5) * (1.0 - i * 0.07)
            yt[s] = max(yt.get(s, 0), w)
        time.sleep(0.12)
    for q in [main] + seeds:
        for i, s in enumerate(g_suggest(q)):
            g[s] = max(g.get(s, 0), 1.0 - i * 0.07)
        time.sleep(0.12)
    return yt, g


def api_top(main):
    sys.path.insert(0, str(ROOT / "lib"))
    from youtube import token, api
    tok, _ = token()
    after = (datetime.datetime.utcnow() - datetime.timedelta(days=365)).strftime("%Y-%m-%dT%H:%M:%SZ")
    G = "https://www.googleapis.com/youtube/v3/"
    q = urllib.parse.urlencode({"part": "snippet", "q": main, "type": "video", "order": "viewCount", "publishedAfter": after,
                                "maxResults": 25, "relevanceLanguage": "en", "regionCode": "US", "safeSearch": "moderate"})
    _, _, b = api("GET", G + "search?" + q, tok)
    ids = [it["id"]["videoId"] for it in json.loads(b).get("items", [])]
    if not ids:
        return []
    _, _, b = api("GET", G + "videos?part=snippet,statistics&id=" + ",".join(ids), tok)
    out = []
    for v in json.loads(b).get("items", []):
        sn = v["snippet"]
        out.append({"id": v["id"], "title": sn["title"], "channel": sn.get("channelTitle"), "views": int(v["statistics"].get("viewCount", 0)),
                    "categoryId": sn.get("categoryId"),
                    "tags": sn.get("tags", []), "hashtags": sorted(set(h.lower() for h in re.findall(r"#(\w+)", sn["title"] + " " + sn.get("description", ""))))})
    return sorted(out, key=lambda x: -x["views"])


def ht_count(tag, hc):
    e = hc.get(tag)
    if e and time.time() - e["t"] < DAYS * 86400:
        return e["videos"]
    n = None
    try:
        t = get("https://www.youtube.com/hashtag/" + urllib.parse.quote(tag))
        m = re.search(r"([0-9][0-9.,]*)\s*([KMB]?) videos", t)
        if m:
            n = float(m.group(1).replace(",", "")) * {"": 1, "K": 1e3, "M": 1e6, "B": 1e9}[m.group(2)]
    except Exception:
        pass
    hc[tag] = {"videos": n, "t": time.time()}
    time.sleep(0.2)
    return n


CATS = {"1": "Film & Animation", "2": "Autos", "10": "Music", "15": "Pets & Animals", "17": "Sports", "19": "Travel", "20": "Gaming",
        "22": "People & Blogs", "23": "Comedy", "24": "Entertainment", "25": "News", "26": "Howto & Style", "27": "Education",
        "28": "Science & Technology", "29": "Nonprofits"}


def categories(top):
    """Owner 6 Dec: which category do the big (1M+ views) videos on this topic use? Count all top results and the 1M+ ones."""
    allc, big = Counter(), Counter()
    for v in top:
        c = CATS.get(v.get("categoryId"), v.get("categoryId"))
        allc[c] += 1
        if v["views"] >= 1_000_000:
            big[c] += 1
    return {"all_top": allc.most_common(), "million_plus": big.most_common()}


def fill_categories(d):
    """Cache written before categories were recorded: one videos.list (1 unit) adds them."""
    ids = [v["id"] for v in d["top_videos"]]
    if not ids:
        return
    sys.path.insert(0, str(ROOT / "lib"))
    from youtube import token, api
    tok, _ = token()
    _, _, b = api("GET", "https://www.googleapis.com/youtube/v3/videos?part=snippet&id=" + ",".join(ids), tok)
    cat = {v["id"]: v["snippet"].get("categoryId") for v in json.loads(b).get("items", [])}
    for v in d["top_videos"]:
        v["categoryId"] = cat.get(v["id"])
    d["categories"] = categories(d["top_videos"])


def research(main, seeds, use_api=True, force=False):
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / (slug(main) + ".json")
    if f.exists() and not force:
        d = json.loads(f.read_text())
        if time.time() - d.get("t", 0) < DAYS * 86400:
            if "categories" not in d:
                fill_categories(d); f.write_text(json.dumps(d, indent=1, ensure_ascii=False))
            d["from_cache"] = True
            return d
    yt, g = autocomplete(main, seeds)
    top = []
    if use_api:
        try:
            top = api_top(main)
        except Exception as e:  # quota or network: autocomplete still useful
            print("API search skipped:", str(e)[:120], file=sys.stderr)
    # keyword scores: autocomplete (YouTube x2, Google x1) + tags of top videos weighted by log views
    score = defaultdict(float)
    for s, w in yt.items():
        score[s.lower()] += 2 * w
    for s, w in g.items():
        score[s.lower()] += w
    tagv = defaultdict(float)
    hts = Counter(); htv = defaultdict(float)
    words = Counter()
    for v in top:
        lw = math.log10(v["views"] + 10)
        for t in set(x.lower().strip() for x in v["tags"]):
            if t and t not in BANNED_TAGS and len(t) <= 40:
                tagv[t] += lw
        for h in v["hashtags"]:
            hts[h] += 1; htv[h] += lw
        for w_ in re.findall(r"[a-z0-9']+", v["title"].lower()):
            if w_ not in STOP and len(w_) > 2:
                words[w_] += 1
    for t, w in tagv.items():
        score[t] += w / 3
    kw = sorted(score.items(), key=lambda x: -x[1])
    hc = json.loads(HT_CACHE.read_text()) if HT_CACHE.exists() else {}
    cand = [h for h, _ in sorted(htv.items(), key=lambda x: -x[1]) if h not in {"shorts", "short", "viral", "fyp", "trending"}][:15]
    hashtags = [{"tag": h, "used_by_top": hts[h], "videos_on_tag": ht_count(h, hc)} for h in cand]
    HT_CACHE.write_text(json.dumps(hc, indent=0))
    d = {"main": main, "seeds": seeds, "t": time.time(), "date": datetime.date.today().isoformat(),
         "keywords": [[k, round(s, 2)] for k, s in kw[:60]],
         "youtube_autocomplete": sorted(yt, key=lambda s: -yt[s])[:60], "google_autocomplete": list(g)[:30],
         "top_videos": [{k: v.get(k) for k in ("id", "title", "channel", "views", "categoryId", "hashtags")} | {"tags": v["tags"][:20]} for v in top[:15]],
         "title_words": words.most_common(25), "hashtags": hashtags, "categories": categories(top),
         "sources": ["YouTube search autocomplete (suggestqueries ds=yt, a-z expansions)", "Google autocomplete",
                     "YouTube Data API search.list order=viewCount last 12 months + videos.list" if top else "API search not used",
                     "youtube.com/hashtag/<tag> video counts"]}
    f.write_text(json.dumps(d, indent=1, ensure_ascii=False))
    return d


def show(d):
    print(f"== {d['main']} ({d['date']}{', cached' if d.get('from_cache') else ''})")
    print("keywords:", "; ".join(k for k, _ in d["keywords"][:30]))
    print("yt autocomplete:", "; ".join(d["youtube_autocomplete"][:25]))
    print("google:", "; ".join(d["google_autocomplete"][:10]))
    print("top titles:", " | ".join(f"{v['title'][:60]} ({v['views']//1000}k)" for v in d["top_videos"][:8]))
    print("title words:", ", ".join(f"{w}:{n}" for w, n in d["title_words"][:15]))
    c = d.get("categories", {})
    print("categories (top / 1M+):", c.get("all_top"), "/", c.get("million_plus"))
    print("hashtags:", ", ".join(f"#{h['tag']}({h['used_by_top']}/{int(h['videos_on_tag']) if h['videos_on_tag'] else '?'})" for h in d["hashtags"]))


if __name__ == "__main__":
    a = sys.argv[1:]
    seeds = []
    while "--seed" in a:
        i = a.index("--seed"); seeds.append(a[i + 1]); del a[i:i + 2]
    use_api = "--no-api" not in a; force = "--force" in a
    a = [x for x in a if not x.startswith("--")]
    show(research(" ".join(a), seeds, use_api, force))
