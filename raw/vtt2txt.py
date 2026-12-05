import re, sys, json

def parse_cues(src):
    content = open(src, encoding='utf-8').read()
    cues = []
    for block in content.split('\n\n'):
        lines = [l for l in block.splitlines() if l.strip()]
        if not lines: continue
        tsline = None
        for l in lines:
            if '-->' in l:
                tsline = l
                break
        if not tsline: continue
        m = re.match(r'(\d+):(\d{2}):(\d{2})\.(\d{3})', tsline)
        if not m: continue
        h, mn, s, ms = m.groups()
        t = int(h)*3600 + int(mn)*60 + int(s)
        text_lines = lines[lines.index(tsline)+1:]
        text = ' '.join(l.strip() for l in text_lines)
        text = re.sub(r'<[^>]+>', '', text)
        text = re.sub(r'\s+', ' ', text).strip()
        cues.append((t, text))
    return cues

def ts(t):
    return f"[{t//3600:02d}:{(t%3600)//60:02d}:{t%60:02d}]"

def convert(src, dst):
    cues = parse_cues(src)
    out = []
    prev_words = []
    for t, text in cues:
        words = text.split()
        # compute delta vs previous
        if not words:
            continue
        # find how many leading words are new
        # auto subs rolling: new text = old + appended
        # find longest suffix of prev that is prefix of words
        added = words
        # try to strip overlap: find max k such that words[:k] == prev[-k:] ... 
        # simpler: find index where cumulative changes
        # Use: new = words[len(common_suffix_of_prev_as_prefix_of_words):]
        k = 0
        maxk = min(len(prev_words), len(words))
        # we want longest prefix of words that matches a suffix of prev_words
        for k in range(maxk, -1, -1):
            if k == 0 or words[:k] == prev_words[-k:]:
                break
        added = words[k:]
        if added:
            out.append(f"{ts(t)} {(' '.join(added))}")
        prev_words = words
    open(dst, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print(dst, len(out), 'lines')

convert(sys.argv[1], sys.argv[2])
