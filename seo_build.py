"""SEO and GEO build for junayedrafi.com.
Run: python3 seo_build.py  (from ~/workspace/portfolio-relay/)
Re-applies all SEO/GEO changes to index.html after a rebuild from
preview-homepage.html via build.py, which would otherwise overwrite them.
It decodes base64 assets to real files, extracts CSS, adds head tags,
schema, FAQ, subpages, robots, sitemap and llms files.
Facts used here are only from the live site and Rafi's LinkedIn/CV
as recorded in memory. No phone number is published, per Rafi's rule.
No TIESF mention, per the pause to 3 Dec 2026.
"""
import base64, json, pathlib, re, shutil
from PIL import Image
import io

ROOT = pathlib.Path(__file__).parent
ASSETS = ROOT / "assets"
SITE = "https://junayedrafi.com"

# --- 1. Decode assets to real files, compress JPEGs ---
sizes = {}
for b64path in sorted(ASSETS.glob("*.b64")):
    name = b64path.name[:-4]  # strip .b64
    out = ASSETS / name
    raw = b64path.read_text(encoding="utf-8", errors="ignore").strip()
    try:
        data = base64.b64decode(raw)
    except Exception as e:
        print("skip decode", name, e); continue
    if name.endswith(".svg"):
        out.write_bytes(data)
        sizes[name] = (24, 24)
    elif name.endswith(".jpg"):
        im = Image.open(io.BytesIO(data)).convert("RGB")
        sizes[name] = im.size
        # keep max width 1600, quality 82, optimised
        if im.size[0] > 1600:
            r = 1600 / im.size[0]
            im = im.resize((1600, int(im.size[1]*r)), Image.LANCZOS)
            sizes[name] = im.size
        im.save(out, "JPEG", quality=82, optimize=True, progressive=True)
    print("decoded", name, sizes[name])

# OG image: hero portrait, square, used as og:image with 1024x1024
hero_src = ASSETS / "img-ddf9d13d3592.jpg"
og = ROOT / "og-image.jpg"
if hero_src.exists():
    shutil.copyfile(hero_src, og)
    print("og-image.jpg copied", og.stat().st_size)

# apple-touch-icon: 180x180 PNG from the hero portrait (was a JPG, which iOS ignores)
if hero_src.exists():
    _hero = Image.open(hero_src).convert("RGB").resize((180, 180), Image.LANCZOS)
    _hero.save(ROOT / "apple-touch-icon.png", "PNG", optimize=True)
    print("apple-touch-icon.png", (ROOT / "apple-touch-icon.png").stat().st_size)

# favicon: sharp-corner JR mark, matches site design (radius 0)
(ROOT / "favicon.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">'
    '<rect width="64" height="64" fill="#09090b"/>'
    '<text x="32" y="42" font-family="monospace" font-size="28" font-weight="700" fill="#fafafa" text-anchor="middle">JR</text></svg>',
    encoding="utf-8")

# --- 2. robots, sitemap, llms ---
(ROOT / "robots.txt").write_text(
    "User-agent: *\nAllow: /\nDisallow: /api/\n\n"
    "User-agent: GPTBot\nAllow: /\n\n"
    "User-agent: PerplexityBot\nAllow: /\n\n"
    "User-agent: ClaudeBot\nAllow: /\n\n"
    "User-agent: Google-Extended\nAllow: /\n\n"
    f"Sitemap: {SITE}/sitemap.xml\n", encoding="utf-8")

pages = [
    ("", "2026-11-28", "1.0", "daily"),
    ("about", "2026-11-28", "0.9", "weekly"),
    ("awards", "2026-11-28", "0.9", "monthly"),
    ("projects", "2026-11-28", "0.8", "monthly"),
    ("events", "2026-11-28", "0.8", "weekly"),
]
urls = ""
for slug, lastmod, prio, freq in pages:
    loc = SITE + "/" + slug if slug else SITE + "/"
    urls += f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod><changefreq>{freq}</changefreq><priority>{prio}</priority></url>\n"
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n',
    encoding="utf-8")

llms = """# Junayed Rafi

> Junayed Mohammad Rafi is an entrepreneur from Dhaka, Bangladesh. Founder of Doyel, since Apr 2024. Student at Daffodil Polytechnic Institute.

## Facts

- Full name: Junayed Mohammad Rafi. Also known as Junayed Rafi.
- Location: Dhaka, Bangladesh.
- Role: Founder of Doyel, Apr 2024 to present.
- Education: Daffodil Polytechnic Institute, Diploma in Engineering, Computer Science, Jul 2025 to Oct 2029.
- First business at age 14. Built and shut down 4 ventures before Doyel.
- Freelance work: 5 years, 50+ clients abroad, 200+ projects finished.
- Awards in 2025: 6.
- Work roles since 2022: 9.

## Pages

- [Home](https://junayedrafi.com/): About, numbers, experience, projects, awards, events.
- [About](https://junayedrafi.com/about): Full bio, education and experience.
- [Awards](https://junayedrafi.com/awards): All 6 awards from 2025, with dates and issuers.
- [Projects](https://junayedrafi.com/projects): Attendex, Islamic counseling website, FusionTechBD, XynoHost, Founder reels, Seed Pen.
- [Events](https://junayedrafi.com/events): Startup Huddle 2026, DDI Expo 2026, National Science and Technology Festival, DPI Innovator, Youth Entrepreneurship Award, ASSET event at DPI, Seed Pen.

## Links

- [LinkedIn](https://www.linkedin.com/in/junayedrafi07)
- [Facebook](https://www.facebook.com/JunayedRafi8)
- [Instagram](https://www.instagram.com/user_rafi)
- [X](https://x.com/use_rafi)
- [Doyel](https://doyelconnect.com)

## Contact

- Email: junayedrafi8@gmail.com
"""
(ROOT / "llms.txt").write_text(llms, encoding="utf-8")

llms_full = llms + """
## Awards 2025

- Recognised as an Innovator, DPI Innovators and Achievers Award 2025. Issued by Daffodil Polytechnic Institute, Dec 2025. Named an Innovator on 23 December 2025.
- Youth Entrepreneurship Award, GEW Bangladesh 2025. Issued by Global Entrepreneurship Network (GEN) Bangladesh, Nov 2025. Presented on 19 November 2025 by Dr. Md. Sabur Khan and Professor Dr. Bidhan Ranjan Roy Poddar.
- 1st Runner-Up, Skill and Innovation Competition. Issued by ASSET Project and Daffodil Polytechnic Institute, Sep 2025.
- Champion, Innovators Business Challenge. Issued by ASSET Project and Daffodil Polytechnic Institute, Sep 2025.
- Champion, Tarunnya Mancha. Issued by Ovilashi Foundation, Aug 2025.
- 1st Runner Up, National Science and Technology Carnival. Issued by Youthpreneur Network and University of Dhaka, Jun 2025.

## Experience, newest first

- Doyel, Founder, Apr 2024 to present.
- BASMAH, Web Designer and Developer, Aug 2025 to Nov 2025.
- Krelex, Jr. WordPress Developer, Jun 2025 to Aug 2025.
- Craflex, Web Designer, Jul 2024 to Jul 2025.
- SQSF Counseling Center, Software Engineer, Jan 2025 to May 2025.
- TechCreativeIT, Web Designer, Jan 2024 to Jul 2024.
- XynoHost, Frontend Web Developer, Jan 2024 to Jun 2024.
- FusionTechBD, Web Specialist, Sep 2023 to Jun 2024.
- Noor Trading Corporation, Social Media Manager, Jul 2022 to Sep 2022.

## Projects

- Attendex: a smart office attendance system. Built on WordPress, hosted on localhost.
- Islamic counseling website: users book a consultant for mental, family, or spiritual issues. Built on WordPress.
- FusionTechBD: a multi vendor affiliate e commerce site.
- XynoHost: a hosting and domain site. WordPress for the main site, PHP for the client area.
- Founder reels: 1 minute reels in Bangla, filmed on iPhone, for young students and early founders.
- Seed Pen: One Pen, One Plant. A plantable pen that started as a class project at DPI. DPI ordered 300 pens for students.

## Frequently asked questions

- Who is Junayed Rafi? Junayed Mohammad Rafi is an entrepreneur from Dhaka, Bangladesh. He is the founder of Doyel, since Apr 2024, and a student at Daffodil Polytechnic Institute.
- What is Doyel? Doyel is the company Rafi founded in Apr 2024. He leads it as founder.
- What awards did Junayed Rafi win in 2025? Six awards in 2025, including Youth Entrepreneurship Award at GEW Bangladesh 2025 and Innovator at the DPI Innovators and Achievers Award 2025.
- Where does Junayed Rafi study? Daffodil Polytechnic Institute, Diploma in Engineering, Computer Science, Jul 2025 to Oct 2029.
- How can I contact Junayed Rafi? Email junayedrafi8@gmail.com, or LinkedIn at linkedin.com/in/junayedrafi07.
"""
(ROOT / "llms-full.txt").write_text(llms_full, encoding="utf-8")

# --- 3. vercel.json with www redirect and caching ---
(ROOT / "vercel.json").write_text(json.dumps({
    "$schema": "https://openapi.vercel.sh/vercel.json",
    "framework": None,
    "cleanUrls": True,
    "redirects": [
        {"source": "/", "has": [{"type": "host", "value": "www.junayedrafi.com"}],
         "destination": "https://junayedrafi.com/", "permanent": True},
        {"source": "/:path*", "has": [{"type": "host", "value": "www.junayedrafi.com"}],
         "destination": "https://junayedrafi.com/:path*", "permanent": True}
    ],
    "headers": [
        {"source": "/sitemap.xml", "headers": [{"key": "Content-Type", "value": "application/xml"}]},
        {"source": "/robots.txt", "headers": [{"key": "Content-Type", "value": "text/plain"}]},
        {"source": "/llms.txt", "headers": [{"key": "Content-Type", "value": "text/plain"}]},
        {"source": "/assets/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]}
    ]
}, indent=2) + "\n", encoding="utf-8")

# .vercelignore: do not deploy the old base64 files, real files are used now
(ROOT / ".vercelignore").write_text("assets/*.b64\nseo_build.py\n", encoding="utf-8")

# --- 4. Extract CSS to style.css ---
index_path = ROOT / "index.html"
html = index_path.read_text(encoding="utf-8")
m = re.search(r"<style>(.*?)</style>", html, re.S)
assert m, "style block not found"
css = m.group(1)
# extra FAQ / about-text / subpage styles, same sharp-corner design
css += """
/* SEO additions: FAQ and about text, same design */
.about-text{font-size:15px;line-height:1.65;margin:0 0 18px;max-width:640px}
.about-text a{color:var(--blue)}
.faq{padding:6px 0 18px}
.faq-item{padding:16px 0;border-bottom:1px solid var(--line)}
.faq-item:last-child{border-bottom:none}
.faq-item h3{font-size:16.5px;font-weight:700;letter-spacing:-0.015em;margin:0 0 6px;line-height:1.35}
.faq-item p{font-size:14.5px;color:var(--muted);margin:0;line-height:1.6;max-width:640px}
.faq-item p a{color:var(--blue)}
.subnav{display:flex;flex-wrap:wrap;gap:8px;padding:14px 0 4px}
.subnav a{font-family:"Geist Mono",monospace;font-size:13px;text-decoration:none;border:1px solid var(--line);background:var(--muted-bg);padding:7px 10px;color:var(--ink)}
.subnav a:hover{color:var(--blue)}
.lead{font-size:15.5px;line-height:1.65;color:var(--muted);max-width:640px;margin:12px 0 0}
.lead b{color:var(--ink)}
"""
(ROOT / "style.css").write_text(css, encoding="utf-8")
html = html.replace(m.group(0), '<link rel="stylesheet" href="/style.css">', 1)

# --- 5. Head: replace old head block ---
old_head = """<meta name="description" content="Junayed Mohammad Rafi. Entrepreneur from Dhaka, Bangladesh. Student at Daffodil Polytechnic Institute. Founder of Doyel, since Apr 2024.">
<link rel="icon" href="data:,">
<title>Junayed Rafi, Entrepreneur from Dhaka</title>"""
new_head = """<meta name="description" content="Junayed Mohammad Rafi is an entrepreneur from Dhaka, founder of Doyel since Apr 2024. Student at Daffodil Polytechnic Institute. 6 awards in 2025.">
<meta name="author" content="Junayed Mohammad Rafi">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#09090b">
<link rel="canonical" href="https://junayedrafi.com/">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="Junayed Rafi">
<meta property="og:title" content="Junayed Rafi, Entrepreneur from Dhaka">
<meta property="og:description" content="Junayed Mohammad Rafi is an entrepreneur from Dhaka, Bangladesh. Founder of Doyel since Apr 2024. 6 awards in 2025.">
<meta property="og:url" content="https://junayedrafi.com/">
<meta property="og:image" content="https://junayedrafi.com/og-image.jpg">
<meta property="og:image:width" content="1024">
<meta property="og:image:height" content="1024">
<meta property="og:image:alt" content="Junayed Rafi in a navy suit, white shirt and blue tie, wearing glasses">
<meta property="profile:first_name" content="Junayed">
<meta property="profile:last_name" content="Rafi">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="Junayed Rafi, Entrepreneur from Dhaka">
<meta name="twitter:description" content="Entrepreneur from Dhaka, Bangladesh. Founder of Doyel since Apr 2024. 6 awards in 2025.">
<meta name="twitter:image" content="https://junayedrafi.com/og-image.jpg">
<meta name="twitter:image:alt" content="Junayed Rafi in a navy suit, white shirt and blue tie, wearing glasses">
<title>Junayed Rafi, Entrepreneur from Dhaka</title>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Person",
      "@id": "https://junayedrafi.com/#person",
      "name": "Junayed Mohammad Rafi",
      "alternateName": "Junayed Rafi",
      "url": "https://junayedrafi.com/",
      "image": "https://junayedrafi.com/og-image.jpg",
      "jobTitle": "Founder",
      "description": "Junayed Mohammad Rafi is an entrepreneur from Dhaka, Bangladesh. Founder of Doyel, since Apr 2024. Student at Daffodil Polytechnic Institute.",
      "address": {"@type": "PostalAddress", "addressLocality": "Dhaka", "addressCountry": "BD"},
      "alumniOf": [
        {"@type": "EducationalOrganization", "name": "Daffodil Polytechnic Institute"},
        {"@type": "EducationalOrganization", "name": "Monipur High School and College"}
      ],
      "worksFor": {"@type": "Organization", "name": "Doyel", "url": "https://doyelconnect.com"},
      "knowsAbout": ["Entrepreneurship", "Student startups", "WordPress", "Web development", "Bangladesh startups"],
      "award": [
        "Youth Entrepreneurship Award, GEW Bangladesh 2025",
        "Innovator, DPI Innovators and Achievers Award 2025",
        "1st Runner-Up, Skill and Innovation Competition 2025",
        "Champion, Innovators Business Challenge 2025",
        "Champion, Tarunnya Mancha 2025",
        "1st Runner Up, National Science and Technology Carnival 2025"
      ],
      "sameAs": [
        "https://www.linkedin.com/in/junayedrafi07",
        "https://www.facebook.com/JunayedRafi8",
        "https://www.instagram.com/user_rafi",
        "https://x.com/use_rafi",
        "https://doyelconnect.com"
      ]
    },
    {
      "@type": "WebSite",
      "@id": "https://junayedrafi.com/#website",
      "url": "https://junayedrafi.com/",
      "name": "Junayed Rafi",
      "description": "Personal portfolio of Junayed Mohammad Rafi, entrepreneur from Dhaka, Bangladesh.",
      "inLanguage": "en",
      "author": {"@id": "https://junayedrafi.com/#person"}
    },
    {
      "@type": "FAQPage",
      "@id": "https://junayedrafi.com/#faq",
      "mainEntity": [
        {"@type": "Question", "name": "Who is Junayed Rafi?", "acceptedAnswer": {"@type": "Answer", "text": "Junayed Mohammad Rafi is an entrepreneur from Dhaka, Bangladesh. He is the founder of Doyel, since Apr 2024, and a student at Daffodil Polytechnic Institute."}},
        {"@type": "Question", "name": "What is Doyel?", "acceptedAnswer": {"@type": "Answer", "text": "Doyel is the company Rafi founded in Apr 2024. He leads it as founder."}},
        {"@type": "Question", "name": "What awards did Junayed Rafi win in 2025?", "acceptedAnswer": {"@type": "Answer", "text": "Six awards in 2025: Youth Entrepreneurship Award at GEW Bangladesh 2025, Innovator at the DPI Innovators and Achievers Award 2025, 1st Runner-Up in the Skill and Innovation Competition, Champion in the Innovators Business Challenge, Champion at Tarunnya Mancha, and 1st Runner Up at the National Science and Technology Carnival."}},
        {"@type": "Question", "name": "Where does Junayed Rafi study?", "acceptedAnswer": {"@type": "Answer", "text": "Daffodil Polytechnic Institute, Diploma in Engineering, Computer Science, Jul 2025 to Oct 2029."}},
        {"@type": "Question", "name": "What work did Junayed Rafi do before Doyel?", "acceptedAnswer": {"@type": "Answer", "text": "Nine work roles since 2022, and 5 years of freelance work with 50+ clients abroad and 200+ projects finished. He started his first business at 14 and built and shut down 4 ventures before Doyel."}},
        {"@type": "Question", "name": "How can I contact Junayed Rafi?", "acceptedAnswer": {"@type": "Answer", "text": "Email junayedrafi8@gmail.com, or LinkedIn at linkedin.com/in/junayedrafi07."}}
      ]
    }
  ]
}
</script>"""
assert old_head in html, "old head not found"
html = html.replace(old_head, new_head, 1)

# --- 6. Replace asset srcs with real files, add width/height/lazy ---
def repl_img(m):
    tag = m.group(0)
    srcm = re.search(r'src="__ASSET__([^"]+?)__([^"]+?)__"', tag)
    if not srcm:
        return tag
    fname = srcm.group(1)  # e.g. img-ddf9...jpg.b64
    real = fname[:-4] if fname.endswith(".b64") else fname
    new_src = f"/assets/{real}"
    tag = tag.replace(srcm.group(0), f'src="{new_src}"')
    # width/height
    if real in sizes:
        w, h = sizes[real]
        if ' width=' not in tag:
            tag = tag.replace("<img ", f'<img width="{w}" height="{h}" ', 1)
    # hero is eager, rest lazy
    if "avatar" in tag:
        if 'fetchpriority' not in tag:
            tag = tag.replace("<img ", '<img fetchpriority="high" ', 1)
    else:
        if 'loading=' not in tag:
            tag = tag.replace("<img ", '<img loading="lazy" decoding="async" ', 1)
    return tag

html = re.sub(r'<img[^>]*>', repl_img, html)

# Remove asset loader script (no longer needed)
html = re.sub(
    r'<script>\s*/\* Asset loader:.*?</script>',
    '<!-- Images are real files in /assets/ now, no base64 loader. -->',
    html, flags=re.S)

# --- 7. About paragraph, FAQ, footer subpage links ---
old_about = """  <div class="about-list">
    <p><span class="dot">&bull;</span><span>I started my first business at 14.</span></p>
    <p><span class="dot">&bull;</span><span>I have built and shut down 4 ventures before this one.</span></p>
    <p><span class="dot">&bull;</span><span>Now I build things for students in Bangladesh, and I learn in public while I do it.</span></p>
  </div>"""
new_about = old_about + """
  <p class="about-text">Junayed Mohammad Rafi is an entrepreneur from Dhaka, Bangladesh. He is the founder of Doyel, since Apr 2024, and a student at Daffodil Polytechnic Institute, where he studies Computer Science. He has 5 years of freelance work, 50+ clients abroad, and 200+ projects finished. In 2025 he won 6 awards for Doyel. Read more on the <a href="/about">About page</a>.</p>"""
assert old_about in html
html = html.replace(old_about, new_about, 1)

# Nav: add FAQ link in desktop and mobile nav
html = html.replace('<a href="#events">Events</a>\n    </nav>',
                    '<a href="#events">Events</a>\n      <a href="#faq">FAQ</a>\n    </nav>', 1)
html = html.replace('<a href="#events">Events</a>\n  </nav>',
                    '<a href="#events">Events</a>\n    <a href="#faq">FAQ</a>\n  </nav>', 1)

faq_html = """
  <div class="strip full"></div>

  <!-- FAQ -->
  <div class="sec-head" id="faq"><h2>FAQ</h2></div>
  <div class="faq">
    <div class="faq-item"><h3>Who is Junayed Rafi?</h3><p>Junayed Mohammad Rafi is an entrepreneur from Dhaka, Bangladesh. He is the founder of Doyel, since Apr 2024, and a student at Daffodil Polytechnic Institute.</p></div>
    <div class="faq-item"><h3>What is Doyel?</h3><p>Doyel is the company Rafi founded in Apr 2024. He leads it as founder. See <a href="/about">About</a> for his full story.</p></div>
    <div class="faq-item"><h3>What awards did Junayed Rafi win in 2025?</h3><p>Six awards in 2025. Youth Entrepreneurship Award at GEW Bangladesh 2025, Innovator at the DPI Innovators and Achievers Award 2025, 1st Runner-Up in the Skill and Innovation Competition, Champion in the Innovators Business Challenge, Champion at Tarunnya Mancha, and 1st Runner Up at the National Science and Technology Carnival. Full list on the <a href="/awards">Awards page</a>.</p></div>
    <div class="faq-item"><h3>Where does Junayed Rafi study?</h3><p>Daffodil Polytechnic Institute, Diploma in Engineering, Computer Science, Jul 2025 to Oct 2029.</p></div>
    <div class="faq-item"><h3>What work did Junayed Rafi do before Doyel?</h3><p>Nine work roles since 2022, and 5 years of freelance work with 50+ clients abroad and 200+ projects finished. He started his first business at 14 and built and shut down 4 ventures before Doyel.</p></div>
    <div class="faq-item"><h3>How can I contact Junayed Rafi?</h3><p>Email <a href="mailto:junayedrafi8@gmail.com">junayedrafi8@gmail.com</a>, or LinkedIn at <a href="https://linkedin.com/in/junayedrafi07">linkedin.com/in/junayedrafi07</a>.</p></div>
  </div>

  <div class="strip full" style="margin-top:16px"></div>
"""
marker = '  <div class="strip full" style="margin-top:16px"></div>\n\n</div>\n</main>'
assert marker in html, "faq insert marker not found"
html = html.replace(marker, faq_html + "\n</div>\n</main>", 1)

# Footer: add subpage links
old_foot = """      <a href="mailto:junayedrafi8@gmail.com">Email</a>"""
new_foot = """      <a href="/about">About</a>
      <a href="/awards">Awards</a>
      <a href="/projects">Projects</a>
      <a href="/events">Events</a>
      <a href="mailto:junayedrafi8@gmail.com">Email</a>"""
assert old_foot in html
html = html.replace(old_foot, new_foot, 1)

index_path.write_text(html, encoding="utf-8")
print("index.html updated, bytes:", len(html))
print("remaining __ASSET__:", html.count("__ASSET__"))
print("style.css bytes:", (ROOT/"style.css").stat().st_size)
