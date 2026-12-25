"""Shows what this session has used so far (reads only the session's own record): python3 tools/usage.py"""
import glob, json, os
p = max(glob.glob(os.path.expanduser('~/.claude/projects/*/*.jsonl')), key=os.path.getmtime); seen = {}
for l in open(p, errors='replace'):
    try: d = json.loads(l)
    except ValueError: continue
    m = d.get('message') or {}
    if d.get('type') == 'assistant' and m.get('usage') and str(m.get('model', '')).startswith('claude'):
        u = m['usage']; seen[m.get('id')] = (d.get('timestamp', ''), u.get('input_tokens', 0), u.get('cache_creation_input_tokens', 0), u.get('cache_read_input_tokens', 0), u.get('output_tokens', 0))
V = sorted(seen.values()); c = [sum(v[1:4]) for v in V]
if V:
    grown = c[-1] - c[0]
    print(f'steps {len(V)} | start {c[0]:,} | now {c[-1]:,} (grown by {grown:,}) | average {sum(c)//len(c):,} | written {sum(v[4] for v in V):,}')
    if c[-1] > 200000: print('MANAGER: over 200,000 -> at the next calm moment write the handover, push, start a fresh manager')
    if grown > 150000: print('FILM / VIDEO SESSION: grown by over 150,000 -> write the handover, push, end')
