import pathlib
ROOT = pathlib.Path(__file__).parent
SITE = "https://junayedrafi.com"

HEAD_SCRIPT = "<script>(function(){try{var t=localStorage.getItem('jr-theme');if(t==='light'||t==='dark'){document.documentElement.setAttribute('data-theme',t);}else if(window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches){document.documentElement.setAttribute('data-theme','dark');}else{document.documentElement.setAttribute('data-theme','light');}}catch(e){document.documentElement.setAttribute('data-theme','light');}})();</script>"

TOGGLE_JS = r"""/* Light / dark mode toggle. Choice is saved, so it stays on every page. */
(function(){
  var btn = document.getElementById('themeBtn');
  if (!btn) return;
  function applyTheme(t){
    document.documentElement.setAttribute('data-theme', t);
    try { localStorage.setItem('jr-theme', t); } catch (e) {}
    var dark = t === 'dark';
    var icon = btn.querySelector('.theme-icon');
    if (icon) icon.textContent = dark ? '\u2600' : '\u263e';
    btn.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
    var m = document.querySelector('meta[name="theme-color"]');
    if (m) m.setAttribute('content', dark ? '#09090b' : '#ffffff');
  }
  var current = document.documentElement.getAttribute('data-theme') || 'light';
  applyTheme(current);
  btn.addEventListener('click', function(){
    var next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    applyTheme(next);
  });
})();
"""

def page(slug, title, desc, h1, lead, body, breadcrumb):
    url = SITE + "/" + slug.replace(".html", "")
    schema = f'''<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@graph": [
    {{"@type": "WebPage", "@id": "{url}#webpage", "url": "{url}", "name": "{title}", "description": "{desc}", "inLanguage": "en", "author": {{"@id": "https://junayedrafi.com/#person"}}, "isPartOf": {{"@id": "https://junayedrafi.com/#website"}}}},
    {{"@type": "BreadcrumbList", "itemListElement": [
      {{"@type": "ListItem", "position": 1, "name": "Home", "item": "https://junayedrafi.com/"}},
      {{"@type": "ListItem", "position": 2, "name": "{breadcrumb}", "item": "{url}"}}
    ]}},
    {{"@type": "Person", "@id": "https://junayedrafi.com/#person", "name": "Junayed Mohammad Rafi", "alternateName": "Junayed Rafi", "url": "https://junayedrafi.com/", "image": "https://junayedrafi.com/og-image.jpg", "jobTitle": "Founder", "sameAs": ["https://www.linkedin.com/in/junayedrafi07", "https://www.facebook.com/JunayedRafi8", "https://www.instagram.com/user_rafi", "https://x.com/use_rafi"]}}
  ]
}}
</script>'''
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light dark">
<meta name="description" content="{desc}">
<meta name="author" content="Junayed Mohammad Rafi">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#09090b">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Junayed Rafi">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://junayedrafi.com/og-image.jpg">
<meta property="og:image:width" content="1024">
<meta property="og:image:height" content="1024">
<meta property="og:image:alt" content="Junayed Rafi in a navy suit, white shirt and blue tie, wearing glasses">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://junayedrafi.com/og-image.jpg">
<title>{title}</title>
{HEAD_SCRIPT}
<link rel="stylesheet" href="/style.css?v=3">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@400;500;600&family=Geist:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
{schema}
</head>
<body>
<header class="topbar">
  <div class="topbar-inner">
    <a class="brand" href="/">Junayed Rafi</a>
    <nav class="nav" aria-label="Main">
      <a href="/">Home</a>
      <a href="/about">About</a>
      <a href="/awards">Awards</a>
      <a href="/projects">Projects</a>
      <a href="/events">Events</a>
    </nav>
    <div class="topbar-actions">
      <button class="theme-btn" id="themeBtn" type="button" aria-label="Switch to dark mode"><span class="theme-icon" aria-hidden="true">\u263e</span></button>
    </div>
  </div>
</header>
<main id="top">
<div class="col">
  <div class="subnav"><a href="/">Home</a><a href="/about">About</a><a href="/awards">Awards</a><a href="/projects">Projects</a><a href="/events">Events</a></div>
  <div class="sec-head"><h1 style="font-size:clamp(26px,5.4vw,34px);font-weight:700;letter-spacing:-0.03em;line-height:1.08;margin:0">{h1}</h1></div>
  <p class="lead">{lead}</p>
{body}
  <div class="strip full" style="margin-top:16px"></div>
</div>
</main>
<footer>
  <div class="foot-col">
    <div class="brand-head">Contact</div>
    <div class="brand-plain"><span class="pixel bp-mark">JR</span><span class="pixel bp-name">JunayedRafi</span></div>
    <div class="foot-links">
      <a href="/about">About</a>
      <a href="/awards">Awards</a>
      <a href="/projects">Projects</a>
      <a href="/events">Events</a>
      <a href="mailto:junayedrafi8@gmail.com">Email</a>
      <a href="https://linkedin.com/in/junayedrafi07" target="_blank" rel="noopener">LinkedIn</a>
      <a href="https://facebook.com/JunayedRafi8" target="_blank" rel="noopener">Facebook</a>
      <a href="https://instagram.com/user_rafi" target="_blank" rel="noopener">Instagram</a>
      <a href="https://x.com/use_rafi" target="_blank" rel="noopener">X</a>
    </div>
  </div>
</footer>
<script>
{TOGGLE_JS}
</script>
</body>
</html>
'''
    (ROOT / slug).write_text(html, encoding="utf-8")
    print("wrote", slug, len(html))

# ABOUT
page("about.html",
 "About Junayed Rafi | Entrepreneur from Dhaka",
 "Junayed Mohammad Rafi, entrepreneur from Dhaka and founder of Doyel since Apr 2024. Student at Daffodil Polytechnic Institute. First business at 14.",
 "About Junayed Rafi",
 "Junayed Mohammad Rafi is an <b>entrepreneur from Dhaka, Bangladesh</b>. He is the <b>founder of Doyel, since Apr 2024</b>, and a student at <b>Daffodil Polytechnic Institute</b>.",
 """
  <div class="strip full"></div>
  <div class="sec-head"><h2>Story</h2></div>
  <p class="about-text">Rafi started his first business at 14. He built and shut down 4 ventures before Doyel. Now he builds things for students in Bangladesh, and he learns in public while he does it.</p>
  <p class="about-text">His freelance work runs 5 years, with 50+ clients abroad and 200+ projects finished. That work started in web development, with WordPress, WooCommerce, Elementor, HTML, CSS, JavaScript, React.js, Figma, Git, GitHub, and Python.</p>
  <div class="strip full"></div>
  <div class="sec-head"><h2>Education</h2></div>
  <div class="tl">
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">DP</span></div><div class="tl-body"><b>Daffodil Polytechnic Institute</b><span class="sub">Diploma in Engineering, Computer Science</span><span class="when">Jul 2025 to Oct 2029</span></div></div>
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">MH</span></div><div class="tl-body"><b>Monipur High School and College</b><span class="sub">Secondary School Certificate, Science, grade 3.28</span><span class="when">Jan 2014 to May 2025</span></div></div>
  </div>
  <div class="strip full"></div>
  <div class="sec-head"><h2>Experience</h2><span class="count">(9)</span></div>
  <p class="sec-note">Nine roles since 2022. Newest first.</p>
  <div class="tl">
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">DO</span></div><div class="tl-body"><b>Doyel</b><span class="sub">Founder</span><span class="when">Apr 2024 to present</span></div></div>
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">BA</span></div><div class="tl-body"><b>BASMAH</b><span class="sub">Web Designer and Developer</span><span class="when">Aug 2025 to Nov 2025</span></div></div>
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">KR</span></div><div class="tl-body"><b>Krelex</b><span class="sub">Jr. WordPress Developer</span><span class="when">Jun 2025 to Aug 2025</span></div></div>
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">CR</span></div><div class="tl-body"><b>Craflex</b><span class="sub">Web Designer</span><span class="when">Jul 2024 to Jul 2025</span></div></div>
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">SQ</span></div><div class="tl-body"><b>SQSF Counseling Center</b><span class="sub">Software Engineer</span><span class="when">Jan 2025 to May 2025</span></div></div>
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">TC</span></div><div class="tl-body"><b>TechCreativeIT</b><span class="sub">Web Designer</span><span class="when">Jan 2024 to Jul 2024</span></div></div>
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">XY</span></div><div class="tl-body"><b>XynoHost</b><span class="sub">Frontend Web Developer</span><span class="when">Jan 2024 to Jun 2024</span></div></div>
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">FT</span></div><div class="tl-body"><b>FusionTechBD</b><span class="sub">Web Specialist</span><span class="when">Sep 2023 to Jun 2024</span></div></div>
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">NO</span></div><div class="tl-body"><b>Noor Trading Corporation</b><span class="sub">Social Media Manager</span><span class="when">Jul 2022 to Sep 2022</span></div></div>
  </div>
  <div class="strip full"></div>
  <div class="sec-head"><h2>The numbers so far</h2></div>
  <div class="numbers">
    <div class="num-row"><span class="lbl">Awards in 2025</span><span class="dots"></span><span class="val">6</span></div>
    <div class="num-row"><span class="lbl">Work roles since 2022</span><span class="dots"></span><span class="val">9</span></div>
    <div class="num-row"><span class="lbl">Years of freelance work</span><span class="dots"></span><span class="val">5</span></div>
    <div class="num-row"><span class="lbl">Clients abroad</span><span class="dots"></span><span class="val">50+</span></div>
    <div class="num-row"><span class="lbl">Projects finished</span><span class="dots"></span><span class="val">200+</span></div>
  </div>
  <p class="about-text">See his <a href="/awards">awards</a>, <a href="/projects">projects</a>, and <a href="/events">events</a>. Contact: <a href="mailto:junayedrafi8@gmail.com">junayedrafi8@gmail.com</a>.</p>
""", "About")

# AWARDS
page("awards.html",
 "Junayed Rafi Awards 2025 | Youth Entrepreneurship Award",
 "Junayed Rafi won 6 awards in 2025, including the Youth Entrepreneurship Award at GEW Bangladesh 2025 and DPI Innovator. Full list here.",
 "Awards",
 "Junayed Mohammad Rafi won <b>6 awards in 2025</b>, all for Doyel. Newest first.",
 """
  <div class="strip full"></div>
  <div class="sec-head"><h2>All 6 awards in 2025</h2></div>
  <div class="awards">
    <div class="award"><h3>Recognised as an Innovator, DPI Innovators and Achievers Award 2025</h3><p class="issued">Issued by Daffodil Polytechnic Institute, Dec 2025</p><div class="desc"><p>Named an Innovator at the DPI Innovators and Achievers Award Ceremony on 23 December 2025, after three months of competitions representing DoyelConnect.</p></div><figure><img loading="lazy" decoding="async" width="1080" height="552" src="/assets/img-219ece4a475a.jpg" alt="Junayed Rafi receiving the Innovator award on stage at the DPI Innovators and Achievers Award Ceremony"></figure></div>
    <div class="award"><h3>Youth Entrepreneurship Award, GEW Bangladesh 2025</h3><p class="issued">Issued by Global Entrepreneurship Network (GEN) Bangladesh, Nov 2025</p><div class="desc"><p>One of three young entrepreneurs honoured at the Youth Entrepreneurship Summit 2025, for the vision behind DoyelConnect. Presented on 19 November 2025 by Dr. Md. Sabur Khan and Professor Dr. Bidhan Ranjan Roy Poddar.</p></div><figure><img loading="lazy" decoding="async" width="648" height="489" src="/assets/img-5ff756bcf676.jpg" alt="Junayed Rafi receiving the Youth Entrepreneurship Award trophy on stage, 19 November 2025"></figure></div>
    <div class="award"><h3>1st Runner-Up, Skill and Innovation Competition</h3><p class="issued">Issued by ASSET Project and Daffodil Polytechnic Institute, Sep 2025</p><div class="desc"><p>1st Runner-Up in the Skill and Innovation Competition, run by the ASSET Project with Daffodil Polytechnic Institute.</p></div><figure><img loading="lazy" decoding="async" width="1600" height="819" src="/assets/img-a363c4ba90dc.jpg" alt="Junayed Rafi and his team holding the 1st Runners Up cheque on stage at the ASSET Institute Level Skills Competition 2025 at DPI"></figure></div>
    <div class="award"><h3>Champion, Innovators Business Challenge</h3><p class="issued">Issued by ASSET Project and Daffodil Polytechnic Institute, Sep 2025</p><div class="desc"><p>Champion in the Innovators Business Challenge, run by the ASSET Project with Daffodil Polytechnic Institute, for DoyelConnect.</p></div><figure><img loading="lazy" decoding="async" width="1238" height="1928" src="/assets/img-d5c45d841afe.jpg" alt="Junayed Rafi holding two framed certificates in front of the ASSET Project backdrop at DPI, 27 September 2025"></figure></div>
    <div class="award"><h3>Champion, Tarunnya Mancha</h3><p class="issued">Issued by Ovilashi Foundation, Aug 2025</p><div class="desc"><p>Champion at Tarunnya Mancha, organised by Ovilashi Foundation, representing DoyelConnect.</p></div></div>
    <div class="award"><h3>1st Runner Up, National Science and Technology Carnival</h3><p class="issued">Issued by Youthpreneur Network and University of Dhaka, Jun 2025</p><div class="desc"><p>1st Runner-Up at the National Science and Technology Carnival, run by Youthpreneur Network with the University of Dhaka, for DoyelConnect.</p></div><figure><img loading="lazy" decoding="async" width="843" height="1249" src="/assets/img-5d2335e9cbad.jpg" alt="Junayed Rafi receiving a 2nd place plaque at the National Science and Technology Festival award ceremony at Dhaka University"></figure></div>
  </div>
  <p class="about-text">Back to <a href="/">home</a>, or see his <a href="/about">about page</a> and <a href="/events">events</a>.</p>
""", "Awards")

# PROJECTS
page("projects.html",
 "Junayed Rafi Projects | Attendex, FusionTechBD, Seed Pen",
 "Projects by Junayed Rafi: Attendex, Islamic counseling website, FusionTechBD, XynoHost, Founder reels, and Seed Pen. DPI ordered 300 Seed Pens.",
 "Projects",
 "Five projects on the main site, plus <b>Seed Pen</b>. All real work, with real dates.",
 """
  <div class="strip full"></div>
  <div class="sec-head"><h2>All projects</h2></div>
  <div class="tl">
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">01</span></div><div class="tl-body"><div class="tl-top"><b>Attendex</b><span class="tag">Portfolio project</span></div><p>A smart office attendance system. Built on WordPress, hosted on localhost.</p></div></div>
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">02</span></div><div class="tl-body"><div class="tl-top"><b>Islamic counseling website</b><span class="tag">Portfolio project</span></div><p>Users book a consultant for mental, family, or spiritual issues. Built on WordPress.</p></div></div>
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">03</span></div><div class="tl-body"><div class="tl-top"><b>FusionTechBD</b><span class="tag">Early client work</span></div><p>A multi vendor affiliate e commerce site.</p></div></div>
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">04</span></div><div class="tl-body"><div class="tl-top"><b>XynoHost</b><span class="tag">Early client work</span></div><p>A hosting and domain site. WordPress for the main site, PHP for the client area.</p></div></div>
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">05</span></div><div class="tl-body"><div class="tl-top"><b>Founder reels</b><span class="tag">1 minute, in Bangla</span></div><p>1 minute reels in Bangla, filmed on iPhone, for young students and early founders.</p></div></div>
    <div class="tl-row"><div class="tl-rail"><span class="tl-ic">SP</span></div><div class="tl-body"><div class="tl-top"><b>Seed Pen</b><span class="tag">One Pen, One Plant</span></div><p>A plantable pen that started as a class project at Daffodil Polytechnic Institute. DPI ordered 300 pens for students.</p><img loading="lazy" decoding="async" width="1080" height="720" src="/assets/img-27562c96c1e4.jpg" alt="Junayed Rafi and the Seed Pen team holding seed pens in front of the One Pen One Plant banner at Daffodil Polytechnic Institute" style="margin-top:10px;width:100%;max-width:440px;aspect-ratio:3/2;object-fit:cover;border:1px solid var(--line)"></div></div>
  </div>
  <p class="about-text">Rafi is the founder of <b>Doyel, since Apr 2024</b>. See his <a href="/about">about page</a> and <a href="/awards">awards</a>.</p>
""", "Projects")

# EVENTS
page("events.html",
 "Junayed Rafi Events | Startup Huddle 2026, DDI Expo",
 "Events with Junayed Rafi: Startup Huddle 2026, DDI Expo 2026, National Science and Technology Festival, DPI Innovator, Youth Entrepreneurship Award.",
 "Events",
 "Seven events, with photos and dates. Newest first on the main site.",
 """
  <div class="strip full"></div>
  <div class="sec-head"><h2>All events</h2></div>
  <div class="ev-list">
    <div class="ev-row"><div class="ev-info"><span class="when">21 Nov 2026</span><b>Startup Huddle 2026</b><p>At Daffodil Polytechnic Institute, during Global Entrepreneurship Week. I spoke about my experience as an entrepreneur and the challenges of starting something new.</p></div><figure class="ev-media"><img loading="lazy" decoding="async" width="1080" height="1080" src="/assets/img-cbffa0f3cf47.jpg" alt="Junayed Rafi in a navy suit speaking into a microphone at Startup Huddle Dhaka"><img loading="lazy" decoding="async" width="1600" height="1067" src="/assets/img-fddf55f623c8.jpg" alt="A speaker addressing the audience at Startup Huddle Dhaka while Junayed Rafi stands beside the Startup Huddle banner"></figure></div>
    <div class="ev-row"><div class="ev-info"><span class="when">29 Jan 2026</span><b>DDI Expo 2026</b><p>I met the Chairman of Daffodil Group, and the founders of Bdjobs, Shikho, and Pathao.</p></div><figure class="ev-media"><img loading="lazy" decoding="async" width="1360" height="1600" src="/assets/img-7fc8c54027b3.jpg" alt="Junayed Rafi standing with other attendees inside the DDI Expo 2026 exhibition hall"><img loading="lazy" decoding="async" width="1600" height="1599" src="/assets/img-a7a837379b87.jpg" alt="Junayed Rafi in a suit with a visitor badge in front of the DDI Expo 2026 backdrop"></figure></div>
    <div class="ev-row"><div class="ev-info"><span class="when">28 Oct 2025</span><b>National Science and Technology Festival</b><p>Award ceremony at Dhaka University. 2nd place in Project Display.</p></div><figure class="ev-media"><img loading="lazy" decoding="async" width="843" height="1249" src="/assets/img-5d2335e9cbad.jpg" alt="Junayed Rafi receiving a 2nd place plaque at the National Science and Technology Festival award ceremony at Dhaka University"></figure></div>
    <div class="ev-row"><div class="ev-info"><span class="when">23 Dec 2025</span><b>DPI Innovator</b><p>Named an Innovator at the DPI Innovators and Achievers Award Ceremony, at my own institute.</p></div><figure class="ev-media"><img loading="lazy" decoding="async" width="1080" height="552" src="/assets/img-219ece4a475a.jpg" alt="Junayed Rafi receiving the Innovator award on stage at the DPI Innovators and Achievers Award Ceremony"></figure></div>
    <div class="ev-row"><div class="ev-info"><span class="when">19 Nov 2025</span><b>Youth Entrepreneurship Award</b><p>From Global Entrepreneurship Network Bangladesh.</p></div><figure class="ev-media"><img loading="lazy" decoding="async" width="648" height="489" src="/assets/img-5ff756bcf676.jpg" alt="Junayed Rafi receiving the Youth Entrepreneurship Award trophy on stage, 19 November 2025"></figure></div>
    <div class="ev-row"><div class="ev-info"><span class="when">27 Sep 2025</span><b>ASSET event at DPI</b><p>1st place in the Business Idea Challenge and 2nd place in Project Presentation. Selected at regional level.</p></div><figure class="ev-media"><img loading="lazy" decoding="async" width="1080" height="840" src="/assets/img-5a4a538ecb9d.jpg" alt="Junayed Rafi presenting his project to a judge at the ASSET skills competition at DPI, 27 September 2025"></figure></div>
    <div class="ev-row"><div class="ev-info"><span class="when">Daffodil Polytechnic Institute</span><b>Seed Pen</b><p>One Pen, One Plant. A plantable pen that started as a class project at DPI. DPI ordered 300 pens for students.</p></div><figure class="ev-media"><img loading="lazy" decoding="async" width="1080" height="720" src="/assets/img-27562c96c1e4.jpg" alt="Junayed Rafi and the Seed Pen team holding seed pens in front of the One Pen One Plant banner at Daffodil Polytechnic Institute"></figure></div>
  </div>
  <p class="about-text">Back to <a href="/">home</a>, or see his <a href="/awards">awards</a>.</p>
""", "Events")
