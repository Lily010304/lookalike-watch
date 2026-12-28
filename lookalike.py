"""Scores domains that imitate a brand (swapped characters, typos, extra words) and says why."""
import sys

SWAPS = [("rn", "m"), ("vv", "w"), ("0", "o"), ("1", "l"), ("3", "e"), ("5", "s")]
CYRILLIC = str.maketrans("\u0430\u0435\u043e\u0440\u0441\u0443\u0445\u0456", "aeopcyxi")
BAIT = ("login", "secure", "verify", "pay", "support", "account", "wallet", "gift", "bank", "update")

def skeleton(label):
    s = label.translate(CYRILLIC)
    for bad, good in SWAPS:
        s = s.replace(bad, good)
    return s

def distance(a, b):
    """Edit distance where swapping two neighbouring letters counts as one edit."""
    d = [[i + j if not i * j else 0 for j in range(len(b) + 1)] for i in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            d[i][j] = min(d[i-1][j] + 1, d[i][j-1] + 1, d[i-1][j-1] + (a[i-1] != b[j-1]))
            if i > 1 and j > 1 and a[i-1] == b[j-2] and a[i-2] == b[j-1]:
                d[i][j] = min(d[i][j], d[i-2][j-2] + 1)
    return d[-1][-1]

def score(brand_domain, seen):
    brand, tld = brand_domain.lower().split(".", 1)
    seen = seen.lower().rstrip(".")
    if seen == brand_domain.lower() or seen.endswith("." + brand_domain.lower()):
        return 0, ["the real domain"]
    if seen.startswith("xn--") or ".xn--" in seen:
        try:
            seen = seen.encode().decode("idna")
        except UnicodeError:
            pass
    label, _, rest = seen.partition(".")
    points, why = 0, []
    if label == brand and rest != tld:
        points, why = 60, [f"same name on .{rest}"]
    elif label != brand and skeleton(label) == skeleton(brand):
        points, why = 90, ["look-alike characters"]
    elif len(brand) >= 5 and distance(label, brand) == 1:
        points, why = 70, ["one typo away"]
    elif brand in skeleton(seen.replace("-", "")):
        points, why = 50, ["brand name inside a longer domain"]
    bait = [w for w in BAIT if w in seen.replace(brand, "")]
    if points and bait:
        points, why = min(100, points + 25), why + [f"bait words: {', '.join(bait)}"]
    return points, why

def rank(brand_domain, domains, threshold=50):
    rows = [(*score(brand_domain, d), d) for d in domains]
    return sorted((r for r in rows if r[0] >= threshold), key=lambda r: -r[0])

if __name__ == "__main__":
    brand = sys.argv[1] if len(sys.argv) > 1 else "example.bh"
    for points, why, domain in rank(brand, ["examp1e.bh", "exmaple.bh", "example-login.com", "secure.example.bh", "example.co", "unrelated.org"]):
        print(points, domain, "; ".join(why))
