import re, sys

def gray(r, g, b):
    return round(0.299 * r + 0.587 * g + 0.114 * b)

def hexsub(m):
    h = m[1]
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    v = gray(*(int(h[i:i + 2], 16) for i in (0, 2, 4)))
    return f"#{v:02x}{v:02x}{v:02x}"

def rgbsub(m):
    v = gray(int(m[1]), int(m[2]), int(m[3]))
    return f"rgb({v}, {v}, {v})"

for path in sys.argv[1:]:
    with open(path, encoding="utf-8") as f:
        s = f.read()
    s = re.sub(r"#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b", hexsub, s)
    s = re.sub(r"rgb\(\s*(\d+),\s*(\d+),\s*(\d+)\s*\)", rgbsub, s)
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)
