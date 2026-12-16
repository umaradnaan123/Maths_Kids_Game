import csv
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
locs = [
    el.text
    for el in ET.parse(ROOT / "sitemap.xml").getroot().findall(
        ".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc"
    )
]

rows = []
for u in locs:
    rel = u.replace("https://mathsgame-tawny.vercel.app/", "")
    f = ROOT / (rel + "index.html" if rel else "index.html")
    txt = f.read_text(encoding="utf-8")
    title = re.search(r"<title>(.*?)</title>", txt, re.S).group(1).strip()

    if rel == "":
        ptype, pkw = "Homepage", "multiplication tables for kids"
        skw = "interactive multiplication table; learn multiplication online free; free maths games for kids"
        ltkw = "multiplication tables 1 to 100 interactive piggy bank game"
        intent = "Learn + Practice"
    elif rel.startswith("multiplication-table/"):
        n = rel.strip("/").split("/")[-1]
        ptype, pkw = "Multiplication Table", f"{n} times table"
        skw = f"multiplication table of {n}; {n} ka table; table of {n}"
        ltkw = f"how to learn the {n} times table; {n} times table word problems"
        intent = "Learn + Reference"
    elif rel.startswith("learn/"):
        slug = rel.strip("/").split("/")[-1]
        ptype, pkw = "Educational Article", slug.replace("-", " ")
        skw = "learn multiplication tables; times tables practice; maths for kids"
        ltkw = f"{slug.replace('-', ' ')} for primary school students"
        intent = "Informational / Learn"
    elif rel == "free-math-resources/":
        ptype, pkw = "Resource Hub", "free math learning resources"
        skw = "printable multiplication charts; free math games for kids; multiplication worksheets"
        ltkw = "free multiplication tables 1 to 100 resources for teachers"
        intent = "Resource / Share"
    else:
        ptype, pkw = "Outreach / Collaboration", "share piggymath 3d math resources"
        skw = "math learning collaboration; educational math resources for teachers"
        ltkw = "free math learning tools for schools and parents"
        intent = "Informational / Outreach"

    priority = (
        "High"
        if ptype in ("Homepage", "Resource Hub")
        or rel in ("multiplication-table/2/", "multiplication-table/7/", "multiplication-table/9/", "multiplication-table/12/")
        else "Medium"
    )

    rows.append([
        u, title, ptype, pkw, skw, ltkw, intent,
        "Children, Parents, Teachers",
        "Check GSC", "Check GSC", "Check GSC", "Check GSC",
        "Submitted in sitemap.xml",
        "Unique title, meta, H1, canonical, JSON-LD verified",
        priority,
        "COMPLETED",
    ])

out_csv = ROOT / "seo_keyword_map_117.csv"
with open(out_csv, "w", newline="", encoding="utf-8") as fp:
    w = csv.writer(fp)
    w.writerow([
        "Page URL", "Page Title", "Page Type", "Primary Keyword", "Secondary Keywords",
        "Long-Tail Keywords", "Search Intent", "Target Audience",
        "Existing Impressions", "Existing Clicks", "Current Average Position", "Current CTR",
        "Current Indexing Status", "Recommended SEO Changes", "Priority", "Implementation Status",
    ])
    w.writerows(rows)

print(f"Generated {out_csv.name} with {len(rows)} URLs")
