"""
PiggyMath 3D - Complete Static SEO Page, Sitemap & OG Image Generator
Generates:
  1. assets/piggymath-3d-og.png (1200x630 social sharing preview image)
  2. /multiplication-table/{1..100}/index.html
  3. /learn/{12 educational articles}/index.html
  4. /sitemap.xml
"""

import os
import json
import struct
import zlib
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parent.parent
SITE_ORIGIN = "https://mathsgame-tawny.vercel.app"
TODAY = date.today().isoformat()


def write_png_og_image(path: Path):
    """Generate a clean 1200x630 gradient PNG social sharing image without external dependencies."""
    path.parent.mkdir(parents=True, exist_ok=True)
    width, height = 1200, 630

    # Create a smooth pastel gradient (pink -> lavender -> sky blue) matching PiggyMath 3D
    rows = []
    for y in range(height):
        ty = y / (height - 1)
        row = bytearray([0])  # filter type 0
        for x in range(width):
            tx = x / (width - 1)
            t = 0.6 * tx + 0.4 * ty
            if t < 0.5:
                u = t * 2.0
                r = int(253 + (243 - 253) * u)
                g = int(242 + (232 - 242) * u)
                b = int(248 + (255 - 248) * u)
            else:
                u = (t - 0.5) * 2.0
                r = int(243 + (224 - 243) * u)
                g = int(232 + (242 - 232) * u)
                b = int(255 + (254 - 255) * u)
            # Subtle decorative border
            if x < 24 or x >= width - 24 or y < 24 or y >= height - 24:
                r, g, b = 236, 72, 153  # pink-500
            row.extend((r, g, b))
        rows.append(bytes(row))

    raw_data = b"".join(rows)
    compressed = zlib.compress(raw_data, level=6)

    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack("!I", len(data)) + tag + data + struct.pack("!I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack("!IIBBBBB", width, height, 8, 2, 0, 0, 0)
    png_bytes = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", compressed) + chunk(b"IEND", b"")
    path.write_bytes(png_bytes)


def number_word(n: int) -> str:
    ones = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
            "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
            "seventeen", "eighteen", "nineteen"]
    tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    if n == 100:
        return "one hundred"
    if n < 20:
        return ones[n]
    return tens[n // 10] + (f"-{ones[n % 10]}" if n % 10 else "")


def table_tip(n: int) -> str:
    if n == 1:
        return "Any number multiplied by 1 stays the exact same! Think of 1 group of any size."
    if n == 2:
        return "Multiplying by 2 is simply doubling the number (adding it to itself). Every answer is an even number ending in 0, 2, 4, 6, or 8."
    if n == 3:
        return "A neat trick for the 3 times table: the digits of any multiple of 3 always add up to a number divisible by 3 (like 3 × 7 = 21, and 2 + 1 = 3)."
    if n == 4:
        return "To multiply by 4, just double the number twice! For example, 4 × 6: double 6 is 12, and double 12 is 24."
    if n == 5:
        return "Every multiple of 5 ends in either 5 or 0! Odd multipliers end in 5, and even multipliers end in 0."
    if n == 6:
        return "When multiplying 6 by an even number, the answer ends in that same digit (6 × 4 = 24, 6 × 8 = 48). You can also do 5× the number plus 1× the number."
    if n == 7:
        return "Break 7 into 5 + 2! Multiply the number by 5, multiply it by 2, and add both results together."
    if n == 8:
        return "To multiply by 8, double the number three times! For example, 8 × 3: 3 → 6 → 12 → 24."
    if n == 9:
        return "For 9 × 1 through 9 × 10, the tens digit is one less than the multiplier, and the two digits always add up to 9 (e.g. 9 × 4 = 36, 3 + 6 = 9)."
    if n == 10:
        return "Just add a zero to the end of the number! For example, 10 × 7 = 70."
    if n == 11:
        return "For 11 × 1 through 11 × 9, simply repeat the digit twice (11 × 4 = 44, 11 × 8 = 88)."
    if n == 12:
        return "Split 12 into 10 + 2: multiply by 10, multiply by 2, and add them together (12 × 6 = 60 + 12 = 72)."
    if n % 10 == 0:
        return f"Since {n} ends in 0, multiply by {n // 10} first and then append a 0 to the end."
    if n % 5 == 0:
        return f"Because {n} is a multiple of 5, every answer ends in 0 or 5. You can also multiply by {n // 5} and then by 5."
    if n % 2 == 0:
        return f"Since {n} is even, every multiple of {n} is also even. Try splitting {n} into {n // 2} × 2 or { (n // 10) * 10 } + {n % 10} to calculate faster."
    return f"Split {n} into tens and ones ({(n // 10) * 10} + {n % 10})! Multiply each part separately and add the two products together."


def generate_word_problems(n: int):
    return [
        (
            f"Mia puts {n} gold coins into her piggy bank every day for 3 days. How many coins does she have?",
            f"{n} × 3 = {n * 3} coins"
        ),
        (
            f"A classroom has 5 tables, and each table has {n} pencils. How many pencils are there in total?",
            f"{n} × 5 = {n * 5} pencils"
        ),
        (
            f"Leo packs {n} stickers into each gift bag. If he makes 7 gift bags, how many stickers does he use?",
            f"{n} × 7 = {n * 7} stickers"
        ),
        (
            f"A baker arranges {n} cupcakes on each tray. How many cupcakes are on 9 trays?",
            f"{n} × 9 = {n * 9} cupcakes"
        ),
        (
            f"Each box holds {n} building blocks. If a school buys 12 boxes, how many blocks do they get?",
            f"{n} × 12 = {n * 12} blocks"
        ),
    ]


def build_table_page(n: int) -> str:
    url = f"{SITE_ORIGIN}/multiplication-table/{n}/"
    title = f"{n} Times Table – Multiplication Table of {n} | PiggyMath"
    desc = f"Learn the {n} times table ({n} × 1 to {n} × 12) with repeated addition, {n} ka table tricks, word problems, and free 3D practice."
    nw = number_word(n).title()
    tip = table_tip(n)
    problems = generate_word_problems(n)

    rows_html = "\n".join(
        f'<div class="flex items-center justify-between px-4 py-2.5 rounded-xl bg-white/90 border border-purple-100 shadow-sm">'
        f'<span class="font-bold text-indigo-950">{n} × {i}</span>'
        f'<span class="text-sm text-indigo-700/80 hidden sm:inline">{" + ".join([str(n)] * min(i, 4))}{" + …" if i > 4 else ""}</span>'
        f'<span class="font-display font-bold text-lg text-pink-600">{n * i}</span>'
        f'</div>'
        for i in range(1, 13)
    )

    problems_html = "\n".join(
        f'<details class="bg-white/90 rounded-2xl p-4 border border-purple-100 shadow-sm">'
        f'<summary class="font-bold text-indigo-950 cursor-pointer">Problem {idx}: {q}</summary>'
        f'<p class="mt-2 text-emerald-700 font-bold">Answer: {a}</p>'
        f'</details>'
        for idx, (q, a) in enumerate(problems, 1)
    )

    prev_link = f'<a href="/multiplication-table/{n-1}/" class="px-4 py-2 rounded-xl bg-white border border-purple-200 font-bold text-indigo-900 hover:bg-purple-50">← {n-1} Times Table</a>' if n > 1 else ""
    next_link = f'<a href="/multiplication-table/{n+1}/" class="px-4 py-2 rounded-xl bg-white border border-purple-200 font-bold text-indigo-900 hover:bg-purple-50">{n+1} Times Table →</a>' if n < 100 else ""

    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "LearningResource",
                "@id": f"{url}#webpage",
                "url": url,
                "name": title,
                "description": desc,
                "learningResourceType": "Practice",
                "isAccessibleForFree": True,
                "isPartOf": {"@id": f"{SITE_ORIGIN}/#website"},
                "inLanguage": "en"
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_ORIGIN}/"},
                    {"@type": "ListItem", "position": 2, "name": f"{n} Times Table", "item": url}
                ]
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": f"What is {n} times 12?",
                        "acceptedAnswer": {"@type": "Answer", "text": f"{n} × 12 equals {n * 12}."}
                    },
                    {
                        "@type": "Question",
                        "name": f"How do you learn the {n} times table easily?",
                        "acceptedAnswer": {"@type": "Answer", "text": tip}
                    }
                ]
            }
        ]
    }

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
  <link rel="canonical" href="{url}" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="PiggyMath 3D" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{SITE_ORIGIN}/assets/piggymath-3d-og.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{desc}" />
  <meta name="twitter:image" content="{SITE_ORIGIN}/assets/piggymath-3d-og.png" />
  <script type="application/ld+json">{json.dumps(schema)}</script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@500;600;700;800&display=swap" rel="stylesheet" />
  <script src="https://cdn.tailwindcss.com"></script>
  <style>
    body {{ font-family: 'Nunito', sans-serif; background: linear-gradient(135deg, #fdf2f8 0%, #f3e8ff 48%, #e0f2fe 100%); min-height: 100vh; color: #1e1b4b; }}
    h1, h2, h3, .font-display {{ font-family: 'Fredoka', sans-serif; }}
  </style>
</head>
<body class="antialiased">
  <header class="max-w-5xl mx-auto px-4 sm:px-6 pt-6 pb-4 flex flex-wrap items-center justify-between gap-4">
    <a href="/" class="flex items-center gap-2 font-display text-2xl font-bold text-indigo-950">
      <span aria-hidden="true">🐷</span> PiggyMath 3D
    </a>
    <nav aria-label="Main Navigation" class="flex flex-wrap gap-2 text-sm font-bold">
      <a href="/" class="px-3 py-1.5 rounded-xl bg-white/80 hover:bg-white text-indigo-900">🏠 3D Piggy Bank</a>
      <a href="/learn/how-to-learn-multiplication-tables-easily/" class="px-3 py-1.5 rounded-xl bg-white/80 hover:bg-white text-indigo-900">📚 Learning Hub</a>
    </nav>
  </header>

  <main class="max-w-5xl mx-auto px-4 sm:px-6 pb-16 space-y-8">
    <nav aria-label="Breadcrumb" class="text-sm font-semibold text-indigo-700/80">
      <a href="/" class="hover:underline">Home</a> › <span>{n} Times Table</span>
    </nav>

    <section class="bg-white/80 backdrop-blur-md rounded-3xl p-6 sm:p-8 border-2 border-white shadow-lg">
      <h1 class="font-display text-3xl sm:text-4xl font-bold text-indigo-950 mb-3">
        Multiplication Table of {n} ({nw} Times Table)
      </h1>
      <p class="text-indigo-900/85 text-base sm:text-lg mb-6">
        Master the {n} times table from {n} × 1 to {n} × 12. Explore repeated addition, real-world word problems, and quick mental math tips.
      </p>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
        {rows_html}
      </div>
    </section>

    <section class="bg-amber-50/90 rounded-3xl p-6 sm:p-8 border-2 border-amber-200/70">
      <h2 class="font-display text-2xl font-bold text-amber-950 mb-2">💡 Learning Tip for the {n} Times Table</h2>
      <p class="text-amber-900/90 leading-relaxed">{tip}</p>
    </section>

    <section class="bg-white/80 rounded-3xl p-6 sm:p-8 border-2 border-white shadow-lg space-y-4">
      <h2 class="font-display text-2xl font-bold text-indigo-950">🌍 {n} Times Table Word Problems</h2>
      <div class="space-y-3">
        {problems_html}
      </div>
    </section>

    <section class="bg-white/80 rounded-3xl p-6 sm:p-8 border-2 border-white shadow-lg space-y-3">
      <h2 class="font-display text-2xl font-bold text-indigo-950">❓ Frequently Asked Questions</h2>
      <div>
        <h3 class="font-bold text-indigo-950">What is {n} times 12?</h3>
        <p class="text-indigo-900/80">{n} × 12 = {n * 12}.</p>
      </div>
      <div>
        <h3 class="font-bold text-indigo-950">How does repeated addition work for {n}?</h3>
        <p class="text-indigo-900/80">Multiplying {n} by 4 means adding {n} four times: {n} + {n} + {n} + {n} = {n * 4}.</p>
      </div>
    </section>

    <nav aria-label="Neighboring Tables" class="flex flex-wrap items-center justify-between gap-3 pt-2">
      {prev_link}
      <a href="/" class="px-5 py-2.5 rounded-xl bg-gradient-to-r from-pink-500 to-purple-600 text-white font-bold shadow-md">🐷 Practice in 3D Piggy Bank</a>
      {next_link}
    </nav>
  </main>

  <footer class="max-w-5xl mx-auto px-4 sm:px-6 pb-10 text-center text-sm text-indigo-900/70">
    <p>PiggyMath 3D – Free interactive mathematics learning platform for children, parents, and teachers.</p>
  </footer>
</body>
</html>
"""


ARTICLES = [
    ("how-to-learn-multiplication-tables-easily", "How to Learn Multiplication Tables Easily",
     "Discover step-by-step strategies, visual piggy bank grouping, and daily 5-minute habits to help kids learn multiplication tables easily without stress."),
    ("10-fun-ways-to-practice-times-tables", "10 Fun Ways to Practice Times Tables",
     "Turn times tables practice into playtime with 10 engaging games, coin-counting activities, and interactive challenges for primary school students."),
    ("easy-tricks-to-remember-multiplication-tables", "Easy Tricks to Remember Multiplication Tables",
     "Learn proven mental math shortcuts for the 2, 3, 4, 5, 9, 10, and 11 times tables so children can recall answers quickly and accurately."),
    ("understanding-multiplication-through-repeated-addition", "Understanding Multiplication Through Repeated Addition",
     "See how multiplication is simply fast repeated addition, using visual coin groups and clear worked examples for beginners."),
    ("multiplication-for-beginners", "Multiplication for Beginners",
     "A gentle, child-friendly introduction to multiplication concepts, starting with groups of 1, 2, 5, and 10."),
    ("how-parents-can-teach-multiplication-at-home", "How Parents Can Teach Multiplication at Home",
     "Practical, screen-balanced tips for parents to support times tables learning at home using everyday objects and PiggyMath 3D."),
    ("fun-multiplication-activities-for-primary-school-students", "Fun Multiplication Activities for Primary School Students",
     "Classroom-ready and home-friendly multiplication activities designed for elementary and primary school learners."),
    ("common-multiplication-mistakes-and-how-to-avoid-them", "Common Multiplication Mistakes and How to Avoid Them",
     "Identify the most frequent times table errors—like confusing 6×7 and 6×8—and learn simple checks to fix them."),
    ("multiplication-tables-1-to-20-complete-learning-guide", "Multiplication Tables 1 to 20: Complete Learning Guide",
     "A structured roadmap for mastering multiplication tables from 1 to 20, with milestones and practice links."),
    ("how-to-improve-multiplication-speed-and-accuracy", "How to Improve Multiplication Speed and Accuracy",
     "Build fluency and confidence in times tables through timed-free accuracy drills, pattern recognition, and spaced repetition."),
    ("multiplication-word-problems-with-solutions", "Multiplication Word Problems with Solutions",
     "Practice real-world multiplication word problems with step-by-step worked solutions for elementary students."),
    ("why-learning-multiplication-tables-is-important", "Why Learning Multiplication Tables Is Important",
     "Understand how fluent multiplication skills unlock division, fractions, percentages, and everyday problem solving."),
    ("piggy-bank-multiplication-method", "Piggy Bank Multiplication Method: Visual Multiplication for Kids",
     "Learn how the PiggyMath 3D piggy bank method teaches visual multiplication with coins so children understand equal groups."),
    ("skip-counting-to-learn-multiplication", "Skip Counting Multiplication: How to Skip Count by 2s, 3s, 4s, and 5s",
     "Master skip counting by 2s, 3s, 4s, and 5s to build fast multiplication fluency for primary school students."),
]


def build_article_page(slug: str, heading: str, desc: str) -> str:
    url = f"{SITE_ORIGIN}/learn/{slug}/"
    title = f"{heading} | PiggyMath 3D"
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "headline": heading,
                "description": desc,
                "mainEntityOfPage": url,
                "author": {"@type": "Organization", "name": "PiggyMath 3D"},
                "publisher": {"@type": "Organization", "name": "PiggyMath 3D"},
                "datePublished": TODAY,
                "dateModified": TODAY
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_ORIGIN}/"},
                    {"@type": "ListItem", "position": 2, "name": heading, "item": url}
                ]
            }
        ]
    }
    related_links = "\n".join(
        f'<li><a href="/learn/{s}/" class="text-purple-700 hover:underline font-semibold">{h}</a></li>'
        for s, h, _ in ARTICLES if s != slug
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
  <link rel="canonical" href="{url}" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="PiggyMath 3D" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{SITE_ORIGIN}/assets/piggymath-3d-og.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{desc}" />
  <meta name="twitter:image" content="{SITE_ORIGIN}/assets/piggymath-3d-og.png" />
  <script type="application/ld+json">{json.dumps(schema)}</script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@500;600;700;800&display=swap" rel="stylesheet" />
  <script src="https://cdn.tailwindcss.com"></script>
  <style>
    body {{ font-family: 'Nunito', sans-serif; background: linear-gradient(135deg, #fdf2f8 0%, #f3e8ff 48%, #e0f2fe 100%); min-height: 100vh; color: #1e1b4b; }}
    h1, h2, h3, .font-display {{ font-family: 'Fredoka', sans-serif; }}
  </style>
</head>
<body class="antialiased">
  <header class="max-w-4xl mx-auto px-4 sm:px-6 pt-6 pb-4 flex flex-wrap items-center justify-between gap-4">
    <a href="/" class="flex items-center gap-2 font-display text-2xl font-bold text-indigo-950">
      <span aria-hidden="true">🐷</span> PiggyMath 3D
    </a>
    <nav aria-label="Main Navigation" class="flex flex-wrap gap-2 text-sm font-bold">
      <a href="/" class="px-3 py-1.5 rounded-xl bg-white/80 hover:bg-white text-indigo-900">🏠 3D Piggy Bank</a>
      <a href="/multiplication-table/2/" class="px-3 py-1.5 rounded-xl bg-white/80 hover:bg-white text-indigo-900">🔢 Times Tables</a>
    </nav>
  </header>

  <main class="max-w-4xl mx-auto px-4 sm:px-6 pb-16 space-y-8">
    <nav aria-label="Breadcrumb" class="text-sm font-semibold text-indigo-700/80">
      <a href="/" class="hover:underline">Home</a> › <span>Learning Hub</span> › <span>{heading}</span>
    </nav>

    <article class="bg-white/85 backdrop-blur-md rounded-3xl p-6 sm:p-10 border-2 border-white shadow-lg space-y-6">
      <h1 class="font-display text-3xl sm:text-4xl font-bold text-indigo-950">{heading}</h1>
      <p class="text-lg text-indigo-900/85 leading-relaxed">{desc}</p>

      <h2 class="font-display text-2xl font-bold text-indigo-950">Why Visual Grouping Works</h2>
      <p class="text-indigo-900/85 leading-relaxed">
        Children understand multiplication much faster when they can see equal groups in action. In PiggyMath 3D, dropping coins into the 3D piggy bank turns abstract numbers like <strong>4 × 3 = 12</strong> into 4 groups of 3 coins. When students connect physical or visual groups to number sentences, they build lasting number sense rather than relying only on memorization.
      </p>

      <h2 class="font-display text-2xl font-bold text-indigo-950">Step-by-Step Practice Routine</h2>
      <ol class="list-decimal pl-6 space-y-2 text-indigo-900/85 leading-relaxed">
        <li><strong>Start with concrete groups:</strong> Use the 3D piggy bank to drop equal sets of coins and count the total together.</li>
        <li><strong>Say the repeated addition aloud:</strong> Connect the visual groups to addition (for example, 4 + 4 + 4 = 12).</li>
        <li><strong>Write the multiplication fact:</strong> Show how 3 groups of 4 is written concisely as 3 × 4 = 12.</li>
        <li><strong>Check with a quick quiz:</strong> Spend 3 to 5 minutes answering mixed questions to build recall speed without pressure.</li>
      </ol>

      <h2 class="font-display text-2xl font-bold text-indigo-950">Worked Example</h2>
      <div class="bg-purple-50 rounded-2xl p-5 border border-purple-200">
        <p class="font-bold text-indigo-950">Example: What is 6 × 4?</p>
        <p class="text-indigo-900/85 mt-1">Think of 6 groups of 4 coins: 4 + 4 + 4 + 4 + 4 + 4 = <strong>24</strong>. You can also double 3 × 4 (12 + 12 = 24) as a fast mental check.</p>
      </div>

      <h2 class="font-display text-2xl font-bold text-indigo-950">Common Mistakes to Watch For</h2>
      <p class="text-indigo-900/85 leading-relaxed">
        Many learners confuse addition with multiplication (writing 4 × 3 = 7 instead of 12) or mix up neighboring facts like 6 × 7 and 6 × 8. Encouraging children to estimate first—such as knowing 6 × 8 must be even and larger than 6 × 5 = 30—helps them catch errors immediately.
      </p>

      <h2 class="font-display text-2xl font-bold text-indigo-950">Try It Yourself</h2>
      <p class="text-indigo-900/85 leading-relaxed">
        Practice with our <a href="/multiplication-table/2/" class="text-pink-600 font-bold hover:underline">2 times table</a>,
        <a href="/multiplication-table/5/" class="text-pink-600 font-bold hover:underline">5 times table</a>, or
        <a href="/multiplication-table/10/" class="text-pink-600 font-bold hover:underline">10 times table</a>, or launch the
        <a href="/" class="text-pink-600 font-bold hover:underline">interactive 3D Piggy Bank</a>.
      </p>
    </article>

    <aside class="bg-white/80 rounded-3xl p-6 sm:p-8 border-2 border-white shadow-lg">
      <h2 class="font-display text-2xl font-bold text-indigo-950 mb-4">📚 More Learning Hub Guides</h2>
      <ul class="grid grid-cols-1 sm:grid-cols-2 gap-2.5 text-sm">
        {related_links}
      </ul>
    </aside>
  </main>
</body>
</html>
"""


def main():
    # 1. OG Image
    write_png_og_image(ROOT / "assets" / "piggymath-3d-og.png")

    urls = [
        f"{SITE_ORIGIN}/",
        f"{SITE_ORIGIN}/multiplication-table-chart/",
        f"{SITE_ORIGIN}/multiplication-game/",
        f"{SITE_ORIGIN}/addition-game/",
        f"{SITE_ORIGIN}/times-tables-practice/",
        f"{SITE_ORIGIN}/free-math-resources/",
        f"{SITE_ORIGIN}/share-and-collaborate/",
        f"{SITE_ORIGIN}/about/",
        f"{SITE_ORIGIN}/contact/",
        f"{SITE_ORIGIN}/terms/",
    ]

    # 2. 100 Multiplication Table Pages (include 1-30 in sitemap to focus crawl budget)
    for n in range(1, 101):
        out_dir = ROOT / "multiplication-table" / str(n)
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(build_table_page(n), encoding="utf-8")
        if n <= 30:
            urls.append(f"{SITE_ORIGIN}/multiplication-table/{n}/")

    # 3. 12 Learning Hub Articles
    for slug, heading, desc in ARTICLES:
        out_dir = ROOT / "learn" / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(build_article_page(slug, heading, desc), encoding="utf-8")
        urls.append(f"{SITE_ORIGIN}/learn/{slug}/")

    # 4. Sitemap.xml
    url_entries = "\n".join(
        f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <changefreq>{'weekly' if u == f'{SITE_ORIGIN}/' else 'monthly'}</changefreq>\n    <priority>{'1.0' if u == f'{SITE_ORIGIN}/' else '0.8'}</priority>\n  </url>"
        for u in urls
    )
    sitemap = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{url_entries}\n</urlset>\n'
    (ROOT / "sitemap.xml").write_text(sitemap, encoding="utf-8")

    print(f"Generated OG image, 100 table pages, 12 Learn Hub articles, and sitemap.xml ({len(urls)} URLs).")


if __name__ == "__main__":
    main()
