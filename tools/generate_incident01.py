"""Generate the Incident 01 log. Usage: python tools/generate_incident01.py > data/incident01.log"""
import random

random.seed(3)
paths = ["/products", "/cart", "/checkout", "/login"]
servers = ["web-1", "web-2", "web-3"]
rows = []
for _ in range(240):
    t = 18 * 3600 + random.randint(0, 40 * 60 - 1)
    sv = random.choice(servers)
    p = random.choices(paths, [4, 3, 3, 2])[0]
    m = "POST" if p in ("/checkout", "/login", "/cart") and random.random() < 0.7 else "GET"
    st, ms = 200, random.randint(60, 140)
    if p == "/products" and random.random() < 0.05:
        st = 404
    if p == "/checkout":
        ms = random.randint(200, 350)
        if t >= 18 * 3600 + 20 * 60 and sv in ("web-1", "web-3"):
            st, ms = 500, random.randint(80, 120)
    rows.append([t, sv, m, p, st, ms])
rows.append([18 * 3600 + 5 * 60 + 11, "web-2", "POST", "/login", 503, 90])
rows.sort()


def fmt(t):
    return f"{t // 3600:02d}:{t % 3600 // 60:02d}:{t % 60:02d}"


print(len(rows))
for t, sv, m, p, st, ms in rows:
    print(f"{fmt(t)} {sv} {m} {p} {st} {ms}ms")
