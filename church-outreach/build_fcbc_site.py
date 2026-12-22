"""Concept website for Faith Community Baptist Church (FCBC), Singapore.

Version 2, rebuilt to the Website Build Brief:
- Audience: people new to FCBC, often invited by a friend.
- One main action everywhere: "Plan your visit".
- First screen says what FCBC is, who it is for, when, and what to do next.
- Headings tell the whole story on their own. Short, plain copy. No long dashes.
- One memorable idea from FCBC's world: their red heart, used with restraint.
- Anything we do not have yet shows as a yellow [NEEDED: ...] tag.

Facts come from FCBC's website (www.app.fcbc.org.sg, checked 22 Dec 2026) and their
official YouTube channel (@fcbcsg).

Run: python3 build_fcbc_site.py   ->   mockups/fcbc/
"""
from pathlib import Path
import json
import shutil
import subprocess

HERE = Path(__file__).parent
OUT = HERE / "mockups" / "fcbc"
SRC = HERE / "sources" / "fcbc"
BASE = "https://www.fcbc.org.sg/"
YT = "https://www.youtube.com/@fcbcsg"
SOC = [("Instagram", "https://www.instagram.com/fcbcsg/"), ("Facebook", "https://www.facebook.com/fcbcsg"), ("YouTube", YT)]
RESPOND = "https://fcbc.sg/iveresponded"
NAV = [("visit.html", "Plan a visit"), ("watch.html", "Watch"), ("next-steps.html", "Get connected"), ("ministries.html", "Ministries"), ("about.html", "About"), ("give.html", "Give")]

VENUES = {
    "tc": ("Touch Centre", "3 Marine Parade Central, Singapore 449409", "Marine Parade (Thomson-East Coast Line)", "15, 31, 36, 43, 47, 48, 134, 135, 196, 197", "Touch+Centre+3+Marine+Parade+Central+Singapore+449409", "locations_tc.jpg"),
    "suntec": ("Suntec Convention Centre", "1 Raffles Boulevard, Level 3, Nicoll Room, Singapore 039593", "Esplanade, Promenade or City Hall", "36, 97, 106, 111, 133, 502, 518, 857", "Suntec+Singapore+Convention+Centre+1+Raffles+Boulevard", "locations_suntec.jpg"),
    "bm": ("Blk 162 Bukit Merah Central", "162 Bukit Merah Central, Singapore 150162, next to Gateway Theatre", "Redhill", "14, 16M, 147, 196, 197, 855, 961", "162+Bukit+Merah+Central+Singapore+150162", "blk162_0.jpg"),
}

SERMONS = [  # official YouTube channel, newest first
    ("lSddDPRNCd8", "A Son is Given: Everlasting Father", "English"),
    ("rOuFOL-eJ6c", "A Son is Given: Mighty God", "English"),
    ("2dIFuSafHXo", "A Son is Given: Wonderful Counsellor", "English"),
    ("0OscNooMjlk", "A Son is Given: Immanuel", "English"),
    ("ew2zUepxKeo", "Good News", "English"),
    ("-7w3yM1t7sI", "Book of James: Practical Faith", "English"),
    ("o6C16BkmWus", "A Heart to Serve", "English"),
    ("N5cLrWmxDbg", "天赐一子 A Son is Given: Everlasting Father", "Bilingual"),
    ("mkPsfj6xvjU", "Life in Christ", "Youth"),
    ("k4iR9iREcu4", "There is Still Room", "Youth"),
    ("Rd_WgiBeAM8", "我的故事，在基督里", "Hokkien"),
    ("zvvu9qnm4mY", "Made for Community", "English"),
]

DESC = {
    "index.html": "FCBC is a church in Marine Parade and Suntec, Singapore. Join us Saturday 7.30pm or Sunday 10am. Services in English, Mandarin, Hokkien and for youth, with classes for kids.",
    "visit.html": "Plan your first visit to FCBC: service times, what happens, kids' classes, and how to get to Touch Centre, Suntec and Bukit Merah.",
    "watch.html": "Watch recent FCBC sermons in English, Bilingual, Youth and Hokkien.",
    "next-steps.html": "After your first visit to FCBC: join a cell group, go for an Encounter Weekend and get baptised.",
    "ministries.html": "FCBC ministries for kids, youth, Mandarin and Hokkien speakers, the Deaf and people with special needs.",
    "about.html": "FCBC was founded in 1986 and is led by Senior Pastor Daniel Khong. Our mission, leaders and history.",
    "give.html": "Give to FCBC by Scan & Pay at a service, online, or by GIRO.",
    "contact.html": "Contact FCBC: email info@fcbc.org.sg or call +65 6424 9400, weekdays 9am to 6pm.",
    "404.html": "Page not found.",
}

ARROW = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>'
NEEDED = []


def need(text):
    NEEDED.append(text)
    return f'<span class="needed">[NEEDED: {text}]</span>'


_dims = {}


def img(name, alt="", cls="", extra=""):
    """<img> with real width/height so the layout never jumps."""
    if name not in _dims:
        w, h = subprocess.run(["identify", "-format", "%w %h", str(SRC / name)], capture_output=True, text=True).stdout.split()
        _dims[name] = (w, h)
    w, h = _dims[name]
    c = f' class="{cls}"' if cls else ""
    return f'<img src="img/{name}" alt="{alt}" width="{w}" height="{h}"{c}{extra}>'


def ext(url, text, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a href="{url}"{c} rel="noopener">{text}</a>'


def cta(label="Plan your visit", cls="btn red"):
    return f'<a class="{cls}" href="visit.html">{label} {ARROW}</a>'


def logo(light=False):
    return f'<a class="brand{" light" if light else ""}" href="index.html" aria-label="FCBC home"><img src="img/heart.png" alt="" width="34" height="32"><span><b>FCBC</b><small>Faith Community Baptist Church</small></span></a>'


def page(fname, title, body, active=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == active else ""}>{t}</a>' for h, t in NAV[1:])
    canon = BASE + ("" if fname == "index.html" else fname)
    full_title = "FCBC | Church in Marine Parade and Suntec, Singapore" if fname == "index.html" else f"{title} | FCBC"
    jsonld = ""
    if fname == "index.html":
        jsonld = '<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org", "@type": "Church", "name": "Faith Community Baptist Church", "alternateName": "FCBC",
            "url": BASE, "foundingDate": "1986", "telephone": "+65 6424 9400", "email": "info@fcbc.org.sg",
            "address": {"@type": "PostalAddress", "streetAddress": "3 Marine Parade Central", "postalCode": "449409", "addressCountry": "SG"},
            "sameAs": [u for _, u in SOC]}) + "</script>"
    html = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{DESC[fname]}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{full_title}"><meta property="og:description" content="{DESC[fname]}"><meta property="og:image" content="{BASE}og.jpg"><meta property="og:url" content="{canon}">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@700;900&family=Inter:wght@400;600;700&display=swap">
<link rel="stylesheet" href="style.css">{jsonld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="concept" role="region" aria-label="About this concept">Concept redesign for FCBC. Not the official website.</div>
<div class="notice" role="region" aria-label="Announcement"><div class="wrap">In December, all weekend services are at <b>Touch Centre</b>. No services at Suntec this month.</div></div>
<header class="hdr"><div class="wrap hrow">
  {logo()}
  <nav class="nav" aria-label="Main">{nav}</nav>
  {cta("Plan your visit", "btn red sm hcta")}
  <button class="menu-btn" aria-expanded="false" aria-controls="menu" aria-label="Open menu"><span></span><span></span></button>
</div></header>
<div class="menu" id="menu" hidden>
  <nav aria-label="Mobile">{''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)}<a href="contact.html">Contact</a></nav>
  <div class="menu-foot">{cta()}<p>Saturday 7.30pm and Sunday 10am<br>Touch Centre, Marine Parade</p></div>
</div>
<main id="main">{body}</main>
<footer class="ftr"><div class="wrap">
  <div class="fgrid">
    <div class="fbrand">{logo(True)}<p>A church in Singapore since 1986. Saturday 7.30pm and Sunday 10am at Touch Centre, Marine Parade.</p>
      <div class="soc">{''.join(ext(u, n) for n, u in SOC)}</div></div>
    <div><h2>Visit</h2><a href="visit.html#times">Service times</a><a href="visit.html#faq">First-time questions</a><a href="visit.html#locations">Locations</a><a href="contact.html">Contact us</a></div>
    <div><h2>Belong</h2><a href="next-steps.html#cell">Cell groups</a><a href="next-steps.html#encounter">Encounter Weekend</a><a href="next-steps.html#baptism">Baptism</a><a href="ministries.html">Ministries</a></div>
    <div><h2>FCBC</h2><a href="watch.html">Sermons</a><a href="about.html">About us</a><a href="give.html">Give</a>{ext("https://www.fcbc.org.sg/zh", "中文")}</div>
  </div>
  <div class="fbot"><span>Church office: 12 Tai Seng Street, #04-01A Luxasia Building, Singapore 534118</span><a href="tel:+6564249400">+65 6424 9400</a><a href="mailto:info@fcbc.org.sg">info@fcbc.org.sg</a></div>
</div></footer>
<div class="dock" aria-hidden="true">{cta("Plan your visit", "btn red")}</div>
<script src="app.js" defer></script>
</body></html>"""
    (OUT / fname).write_text(html)


def phead(title, lead, image, pos="center"):
    return f'''<section class="phead"><div class="wrap phin"><div><h1>{title}</h1><p class="lead">{lead}</p></div>
{img(image, "", "phimg", f' style="object-position:{pos}" fetchpriority="high"')}</div></section>'''


def sermon(vid, title, lang, big=False):
    return f'''<a class="scard{' big' if big else ''}" href="https://www.youtube.com/watch?v={vid}" rel="noopener">
<span class="sthumb">{img("yt_" + vid + ".jpg")}<span class="play">{PLAY}</span></span>
<span class="smeta"><span class="tag">{lang} service</span><b>{title}</b></span></a>'''


def mapframe(key):
    v = VENUES[key]
    return f'<iframe class="map" title="Map to {v[0]}" src="https://maps.google.com/maps?q={v[4]}&z=16&output=embed" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>'


TIMES = [  # venue, day, time, service, note
    ("tc", "Saturday", "2.30pm to 4pm", "Hokkien", ""),
    ("tc", "Saturday", "5pm to 6.40pm", "Youth", "Ages 13 to 19"),
    ("tc", "Saturday", "7.30pm to 9.30pm", "English", "Kids' classes"),
    ("tc", "Sunday", "10am to 12pm", "Bilingual", "Mandarin and English. Kids' classes"),
    ("suntec", "Saturday", "7.30pm to 9.30pm", "English", "Kids' classes"),
    ("suntec", "Sunday", "10am to 12pm", "Bilingual", "Kids' classes"),
    ("bm", "Saturday", "2.50pm to 4.30pm", "Mint", "For people with special needs and caregivers"),
    ("bm", "Sunday", "10am to 12pm", "Deaf", ""),
]

FAQ = [
    ("How long is a service?", "About two hours. There is live worship, a Bible message and a time of prayer at the front for anyone who wants it."),
    ("When should I arrive?", "Doors open 20 to 30 minutes before each service. Our welcome team will show you where to go."),
    ("What about my kids?", "Kids' classes (GKidz) run during the Saturday 7.30pm and Sunday 10am services. Registration closes 5 minutes after the service starts, so come a little early."),
    ("Which service is in my language?", "Saturday 7.30pm is in English. Sunday 10am is Bilingual, in Mandarin and English. Hokkien is on Saturday at 2.30pm. Youth is on Saturday at 5pm."),
    ("How do I get to Touch Centre?", "Take the Thomson-East Coast Line to Marine Parade MRT. Buses 15, 31, 36, 43, 47, 48, 134, 135, 196 and 197 also stop nearby."),
    ("Is there parking?", None),
    ("What should I wear?", None),
    ("Can I watch online first?", "Yes. Recent sermons are on our YouTube channel."),
]


def faq_html():
    items = ""
    for q, a in FAQ:
        ans = a if a else need(f"FCBC's answer to: {q}")
        items += f'<details><summary>{q}</summary><p>{ans}</p></details>'
    return f'<div class="faq">{items}</div>'


def build():
    NEEDED.clear()
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "img").mkdir(parents=True)
    for f in SRC.iterdir():
        shutil.copy(f, OUT / "img" / f.name)
    (OUT / "style.css").write_text(CSS)
    (OUT / "app.js").write_text(JS)

    # ================= HOME =================
    home = f'''
<section class="hero">
  {img("worship-hands.jpg", "A worship leader sings with her hand raised during a service", "hero-img", ' fetchpriority="high"')}
  <div class="wrap hero-in">
    <p class="kicker">Church in Marine Parade and Suntec, Singapore</p>
    <h1>Find your church family this weekend</h1>
    <p class="lead">Join us Saturday 7.30pm or Sunday 10am. Services in English, Mandarin, Hokkien and for youth, with classes for kids.</p>
    <div class="ctas">{cta("Plan your visit", "btn red lg")}<a class="btn ghost lg" href="#times">See service times</a></div>
  </div>
</section>

<section class="proof" aria-label="FCBC at a glance"><div class="wrap plist">
  <div><b>40 years</b><span>A church in Singapore since 1986</span></div>
  <div><b>5 congregations</b><span>English, Chinese, Hokkien, youth and children</span></div>
  <div><b>3 locations</b><span>Marine Parade, Suntec and Bukit Merah</span></div>
  <div><b>200+</b><span>Volunteers in our worship ministry</span></div>
</div></section>

<section class="sec" id="times"><div class="wrap">
  <h2>Saturday 7.30pm or Sunday 10am at Touch Centre</h2>
  <p class="sub">3 Marine Parade Central. Nearest MRT: Marine Parade.</p>
  <ul class="tlist">
    <li><span class="d">Sat</span><span class="t">2.30pm</span><b>Hokkien</b><span class="n">For Hokkien speakers</span></li>
    <li><span class="d">Sat</span><span class="t">5pm</span><b>Youth</b><span class="n">Ages 13 to 19</span></li>
    <li><span class="d">Sat</span><span class="t">7.30pm</span><b>English</b><span class="n">Kids' classes available</span></li>
    <li><span class="d">Sun</span><span class="t">10am</span><b>Bilingual</b><span class="n">Mandarin and English. Kids' classes available</span></li>
  </ul>
  <div class="row-actions">{cta()}<a class="link" href="visit.html#locations">Suntec and Bukit Merah times {ARROW}</a></div>
</div></section>

<section class="sec tint"><div class="wrap split">
  <div>
    <h2>Your first visit takes about two hours</h2>
    <ol class="hsteps">
      <li><b>Arrive 20 minutes early.</b> Our welcome team will show you where to sit.</li>
      <li><b>Check in your kids.</b> GKidz has classes from 18 months to 12 years.</li>
      <li><b>Worship and a Bible message.</b> Stay for prayer at the end if you want it.</li>
      <li><b>Tell us you came.</b> Fill in a short form and we will help you get connected.</li>
    </ol>
    <div class="row-actions">{cta("Plan your visit")}<a class="link" href="visit.html#faq">First-time questions {ARROW}</a></div>
  </div>
  {img("hosts-screen.jpg", "Two service hosts welcome the congregation on stage", "rimg")}
</div></section>

<section class="sec"><div class="wrap">
  <h2>What people say about FCBC</h2>
  <blockquote class="quote">{need("a short story from a member or newcomer, with their name and permission")}</blockquote>
</div></section>

<section class="sec dark"><div class="wrap">
  <h2>This Christmas: A Son is Given, a series on Isaiah 9:6</h2>
  <p class="sub">Not ready to visit yet? Watch a sermon first.</p>
  <div class="lgrid">{sermon(*SERMONS[0], big=True)}<div class="lside">{"".join(sermon(*s) for s in SERMONS[1:4])}</div></div>
  <div class="row-actions"><a class="link light" href="watch.html">All recent sermons {ARROW}</a></div>
</div></section>

<section class="sec"><div class="wrap">
  <h2>After your visit, belong in a small group</h2>
  <p class="sub">FCBC has been a cell church since 1988. A cell group is a few people who meet each week to pray, read the Bible and look out for each other.</p>
  <div class="photorow">
    {img("dscf6981.jpg", "Young people in a cell group smiling together")}
    {img("dscf0487.jpg", "Young people worshipping at a youth service")}
    {img("worship-duo.jpg", "Two worship leaders singing on stage")}
  </div>
  <div class="row-actions"><a class="link" href="next-steps.html">How to join a cell group {ARROW}</a></div>
</div></section>

<section class="sec tint"><div class="wrap">
  <h2>Kids, youth, Mandarin, Hokkien and Deaf services</h2>
  <ul class="mlist">
    <li><a href="ministries.html#gkidz"><b>GKidz</b><span>18 months to 12 years, during the Saturday 7.30pm and Sunday 10am services</span>{ARROW}</a></li>
    <li><a href="ministries.html#youth"><b>Youth</b><span>Ages 13 to 19, Saturday 5pm at Touch Centre</span>{ARROW}</a></li>
    <li><a href="ministries.html#chinese"><b>Mandarin and Hokkien</b><span>Bilingual on Sunday 10am, Hokkien on Saturday 2.30pm</span>{ARROW}</a></li>
    <li><a href="ministries.html#spm"><b>Deaf and special needs</b><span>Deaf service on Sunday 10am, Mint on Saturday 2.50pm, at Bukit Merah</span>{ARROW}</a></li>
  </ul>
</div></section>

<section class="sec"><div class="wrap split">
  {img("pastor-placeholder.png", "", "rimg ph")}
  <div>
    <h2>Led by Senior Pastor Daniel Khong</h2>
    <p class="body">Senior Pastor Daniel Khong and Deputy Senior Pastor Serene Tang have led FCBC since 2019. FCBC was founded in 1986 by Apostle Lawrence Khong and Rev Dr Nina Khong, who now serve as Apostolic Overseers.</p>
    <p class="body">{need("photo of Senior Pastor Daniel Khong and Deputy Senior Pastor Serene Tang")}</p>
    <div class="row-actions"><a class="link" href="about.html">About FCBC {ARROW}</a></div>
  </div>
</div></section>

<section class="forty"><div class="wrap fortyin">
  <div class="big40" aria-hidden="true">40</div>
  <div><h2>1986 to 2026: 40 years of God's faithfulness</h2><p>We celebrated our 40th anniversary this year with the theme "Our Call: Faithful Then, Faithful Now".</p>
  <div class="row-actions">{ext("https://www.youtube.com/watch?v=oPZT3lWGhOE", PLAY + "Watch the anniversary service", "btn white")}</div></div>
</div></section>

<section class="sec final"><div class="wrap center">
  <h2>We saved you a seat this weekend</h2>
  <p class="sub c">Saturday 7.30pm or Sunday 10am at Touch Centre, 3 Marine Parade Central.</p>
  <div class="row-actions c">{cta("Plan your visit", "btn red lg")}{ext("https://www.google.com/maps/dir/?api=1&destination=" + VENUES["tc"][4], "Get directions", "btn line lg")}</div>
</div></section>'''
    page("index.html", "Home", home)

    # ================= VISIT =================
    rows = ""
    for key in ["tc", "suntec", "bm"]:
        v = VENUES[key]
        trs = "".join(f"<tr><th scope=row>{d}</th><td>{t}</td><td><b>{n}</b>{f'<br><span>{note}</span>' if note else ''}</td></tr>" for k, d, t, n, note in TIMES if k == key)
        dec = '<p class="flag">No Suntec services in December. Please come to Touch Centre.</p>' if key == "suntec" else ""
        rows += f'''<article class="loc" id="{key}">
<div class="locinfo"><h3>{v[0]}</h3><p>{v[1]}</p>{dec}
<table class="ttable"><caption class="sr">Service times at {v[0]}</caption><tbody>{trs}</tbody></table>
<dl><dt>MRT</dt><dd>{v[2]}</dd><dt>Bus</dt><dd>{v[3]}</dd></dl>
{ext("https://www.google.com/maps/dir/?api=1&destination=" + v[4], "Get directions " + ARROW, "btn line sm")}</div>
{mapframe(key)}</article>'''
    visit = phead("Plan your first weekend at FCBC", "Everything you need to know before you come, in one page.", "worship-blue.jpg", "60% 30%") + f'''
<section class="sec" id="times"><div class="wrap">
  <h2>Pick a service: Saturday 7.30pm or Sunday 10am</h2>
  <p class="sub">Most newcomers come to Touch Centre in Marine Parade. Services also run at Suntec and Bukit Merah.</p>
  <div id="locations">{rows}</div>
</div></section>
<section class="sec tint" id="gkidz"><div class="wrap split">
  {img("dsc_8218.jpg", "Children and leaders at a GKidz event", "rimg")}
  <div><h2>Kids' classes from 18 months to 12 years</h2>
  <p class="body">GKidz runs during the Saturday 7.30pm and Sunday 10am services at Touch Centre and Suntec. No tickets needed.</p>
  <table class="ttable clubs"><caption class="sr">GKidz clubs by age</caption><tbody><tr><th scope=row>David Club</th><td>18 months to 4 years</td></tr><tr><th scope=row>Timothy Club</th><td>5 to 9 years</td></tr><tr><th scope=row>Barnabas Club</th><td>10 to 12 years</td></tr></tbody></table>
  <p class="fine">Registration closes 5 minutes after the service starts. Children aged 18 months to 4 years get a quick hand, foot and mouth check first.</p></div>
</div></section>
<section class="sec" id="faq"><div class="wrap narrow">
  <h2>Questions first-time visitors ask</h2>
  {faq_html()}
</div></section>
<section class="sec tint final"><div class="wrap center">
  <h2>Came for the first time? Tell us</h2>
  <p class="sub c">Fill in FCBC's "I've Responded" form and the team will help you get connected.</p>
  <div class="row-actions c">{ext(RESPOND, "Fill in the form " + ARROW, "btn red lg")}</div>
  <p class="fine c">Prefer email? Write to connectwithus@fcbc.org.sg</p>
</div></section>'''
    page("visit.html", "Plan your visit", visit, "visit.html")

    # ================= WATCH =================
    tabs = ["All", "English", "Bilingual", "Youth", "Hokkien"]
    watch = phead("Watch a recent sermon", "Messages from our English, Bilingual, Youth and Hokkien services.", "img_5497.jpg") + f'''
<section class="sec"><div class="wrap">
  <div class="filters" role="group" aria-label="Show sermons from">{"".join(f'<button type="button" class="chip" data-filter="{t}" aria-pressed="{"true" if t == "All" else "false"}">{t}</button>' for t in tabs)}</div>
  <div class="sgrid">{"".join(f'<div class="sitem" data-lang="{s[2]}">{sermon(*s)}</div>' for s in SERMONS)}</div>
  <div class="row-actions">{ext(YT, "More on YouTube " + ARROW, "btn line")}</div>
</div></section>
<section class="sec tint final"><div class="wrap center"><h2>Hear it in person this weekend</h2><div class="row-actions c">{cta("Plan your visit", "btn red lg")}</div></div></section>'''
    page("watch.html", "Watch", watch, "watch.html")

    # ================= NEXT STEPS =================
    nsteps = phead("Three steps after your first visit", "Join a cell group, go for an Encounter Weekend, then get baptised.", "dscf6981.jpg") + f'''
<section class="sec" id="cell"><div class="wrap split">
  <div><p class="stepno">1</p><h2>Join a cell group near you</h2><p class="body">FCBC has been a cell church since 1988. In a cell group you pray, read the Bible and share life with a few people each week.</p>
  <div class="row-actions">{ext("https://www.fcbc.org.sg/pastoral-care/join-a-cell-group", "Find me a cell group " + ARROW, "btn red")}</div></div>
  {img("dscf6981.jpg", "Young people in a cell group", "rimg")}
</div></section>
<section class="sec tint" id="encounter"><div class="wrap split">
  {img("worship-hands.jpg", "Worship during a service", "rimg")}
  <div><p class="stepno">2</p><h2>Go for an Encounter Weekend</h2><p class="body">A weekend set apart to meet God. Experience His forgiveness and the assurance of salvation. Receive inner healing and freedom from the past. Be filled with the Holy Spirit.</p>
  <div class="row-actions">{ext("https://www.fcbc.org.sg/equipping/equipping-schedule", "See upcoming dates " + ARROW, "btn red")}</div>
  <p class="fine">Questions? Email equip_admin@fcbc.org.sg</p></div>
</div></section>
<section class="sec" id="baptism"><div class="wrap split">
  <div><p class="stepno">3</p><h2>Get baptised and become a member</h2>
  <ol class="hsteps"><li><b>Send the form.</b> Email the membership application to membership@fcbc.org.sg.</li><li><b>Attend one class.</b> New Members' and Baptism Class, Sunday 1pm to 4pm, lunch provided.</li><li><b>Be baptised.</b> At a Baptism Service at Touch Centre.</li></ol>
  <div class="row-actions">{ext("https://www.fcbc.org.sg/pastoral-care/baptism", "Baptism dates and forms " + ARROW, "btn red")}</div></div>
  <blockquote class="verse">"Go and make disciples of all nations, baptising them in the name of the Father and of the Son and of the Holy Spirit."<cite>Matthew 28:19</cite></blockquote>
</div></section>
<section class="sec tint"><div class="wrap">
  <h2>Classes to help you grow</h2>
  <ul class="mlist plain">
    <li><div><b>Bible Study Made Easy</b><span>How the Bible fits together, and how to study it yourself.</span></div></li>
    <li><div><b>Hearing the Voice of God</b><span>Learn to listen to God and recognise His voice.</span></div></li>
    <li><div><b>Old and New Testament overviews</b><span>Short courses on the big story of the Bible.</span></div></li>
    <li><div><b>Churchwide prayer meeting</b><span>Every Wednesday at 8pm.</span></div></li>
  </ul>
</div></section>'''
    page("next-steps.html", "Get connected", nsteps, "next-steps.html")

    # ================= MINISTRIES =================
    def mrow(id_, title, lead, text, image, alt, extra="", tint=False, flip=False):
        pic = img(image, alt, "rimg")
        words = f'<div><h2>{title}</h2><p class="who">{lead}</p>{text}{extra}</div>'
        return f'<section class="sec{" tint" if tint else ""}" id="{id_}"><div class="wrap split">{(pic + words) if flip else (words + pic)}</div></section>'
    mins = phead("Ministries for every age and language", "Kids, youth, Mandarin and Hokkien speakers, the Deaf and people with special needs.", "hosts-screen.jpg") + \
        mrow("gkidz", "GKidz: classes for kids aged 18 months to 12 years", "Led by Pastor Cheong Pui Leng", '<p class="body">Kids learn to love God and grow in good character. Classes run during the Saturday 7.30pm and Sunday 10am services.</p>', "dsc_8218.jpg", "GKidz children and leaders", f'<div class="row-actions">{ext("https://fcbc.sg/gkidzvolunteer", "Volunteer with GKidz " + ARROW, "link")}</div>') + \
        mrow("youth", "Youth: Saturdays 5pm for ages 13 to 19", "Led by Pastor Charmaine Cheong", '<p class="body">Encounter God, Empower Youth, Engage Community, Enjoy Family. Youth cells meet in schools and neighbourhoods too.</p>', "youth_staff.jpg", "The FCBC Youth pastoral team", tint=True, flip=True) + \
        mrow("chinese", "Mandarin on Sundays, Hokkien on Saturdays", "Led by Pastor Eugene Tan", '<p class="body">The Bilingual service is on Sunday at 10am. It started in 1993 and today has young and older members from Singapore and across Asia.</p><p class="body">The Hokkien service is on Saturday at 2.30pm at Touch Centre. It started in 2000 with 30 people and now has about 600. Buses pick people up before the service.</p>', "img_5497.jpg", "A bilingual service at Touch Centre") + \
        mrow("spm", "Deaf and special needs services at Bukit Merah", "Special People Ministry, since 1989", '<p class="body">A place where the deaf and people with disabilities can worship freely and use their gifts. The Deaf service is on Sunday at 10am. Mint (Minds in Christ) is on Saturday at 2.50pm. Both meet at Blk 162 Bukit Merah Central.</p>', "spm.jpg", "Special People Ministry members and volunteers", tint=True, flip=True) + \
        mrow("worship", "Over 200 volunteers lead our worship", "Led by Pastor Cheryl Tan and Pastor Roger Lee", '<p class="body">Musicians, singers, dancers, production crew and choir. The team is not recruiting right now.</p>', "worship-duo.jpg", "Worship leaders on stage") + \
        mrow("missions", "Missions from Timor-Leste to Japan", "G12 and Missions", '<p class="body">Join a short mission trip, the year-long Gideonite programme, or support missions by praying and giving. In 2014 FCBC started FCBC Sendai in Japan, led by Pastors Caleb and Christina Chan.</p>', "howtocontribute_0.jpg", "A mission team teaching a class", f'<div class="row-actions">{ext("https://www.fcbc.org.sg/g12-and-missions/participating-g12-mission-trips", "Join a mission trip " + ARROW, "link")}</div>', tint=True, flip=True)
    page("ministries.html", "Ministries", mins, "ministries.html")

    # ================= ABOUT =================
    miles = [("1986", "Rev Lawrence Khong starts FCBC. Church volunteers begin caring for latchkey kids, the start of TOUCH Community Services."), ("1988", "FCBC becomes a cell church."),
             ("1993", "Touch Centre opens in Marine Parade."), ("2002", "FCBC joins the G12 cell church movement."),
             ("2003", "943 people are baptised, the most in any year."), ("2014", "FCBC Sendai starts in Japan."),
             ("2019", "Senior Pastor Daniel Khong and Deputy Senior Pastor Serene Tang take over leadership."), ("2026", "FCBC turns 40.")]
    about = phead("Founded in 1986, now 40 years in Singapore", "Faith Community Baptist Church exists to preach the gospel, build the church, serve the nations and bless society.", "dsc06954.jpg") + f'''
<section class="sec"><div class="wrap split">
  {img("pastor-placeholder.png", "", "rimg ph")}
  <div><h2>Led by Senior Pastor Daniel Khong and Deputy Senior Pastor Serene Tang</h2>
  <p class="body">They have led FCBC since August 2019. Founders Apostle Lawrence Khong and Rev Dr Nina Khong now serve as Apostolic Overseers.</p>
  <p class="body">{need("photo of the senior pastors")}</p></div>
</div></section>
<section class="sec tint"><div class="wrap">
  <h2>40 years in eight moments</h2>
  <ol class="timeline">{"".join(f"<li><b>{y}</b><p>{t}</p></li>" for y, t in miles)}</ol>
</div></section>
<section class="sec" id="touch"><div class="wrap split">
  <div><h2>We started TOUCH Community Services</h2><p class="body">In 1986, FCBC volunteers began caring for latchkey children. In 1992 the work became TOUCH Community Services, a registered charity that supports families and people in need across Singapore.</p>
  <p class="body">FCBC is also part of LoveSingapore, churches working together to bless Singapore.</p></div>
  {img("dsc06954.jpg", "Worship at a weekend service", "rimg")}
</div></section>
<section class="sec tint final"><div class="wrap center"><h2>Come and meet us this weekend</h2><div class="row-actions c">{cta("Plan your visit", "btn red lg")}</div></div></section>'''
    page("about.html", "About", about, "about.html")

    # ================= GIVE =================
    give = phead("Give by Scan & Pay, online or GIRO", "Your tithes and offerings support FCBC's work in Singapore and overseas.", "worship-duo.jpg") + f'''
<section class="sec"><div class="wrap narrow">
  <ul class="mlist plain">
    <li><div><b>At a service</b><span>Scan the Scan &amp; Pay QR code shown on screen, using your bank's app.</span></div></li>
    <li><div><b>Online, any day</b><span>Give at fcbc.org.sg/offering.</span>{ext("https://www.fcbc.org.sg/offering", "Give online " + ARROW, "link")}</div></li>
    <li><div><b>By GIRO</b><span>Set up a regular tithe or missions pledge.</span>{ext("https://fcbc.org.sg/sites/default/files/210608_giro_application_form_-_tithe.pdf", "Tithe GIRO form (PDF) " + ARROW, "link")}{ext("https://fcbc.org.sg/sites/default/files/210608_giro_application_form_-_missions_faith_pledge.pdf", "Missions pledge GIRO form (PDF) " + ARROW, "link")}</div></li>
  </ul>
  <blockquote class="verse">"God loves a cheerful giver."<cite>2 Corinthians 9:7</cite></blockquote>
</div></section>'''
    page("give.html", "Give", give, "give.html")

    # ================= CONTACT =================
    contact = phead("Email, call or message FCBC", "We reply to emails as soon as we can. For anything urgent, call on a weekday.", "host-red.jpg", "50% 25%") + f'''
<section class="sec"><div class="wrap narrow">
  <ul class="mlist plain">
    <li><div><b>Email</b><span><a class="inline" href="mailto:info@fcbc.org.sg">info@fcbc.org.sg</a>. Include your name and your question.</span></div></li>
    <li><div><b>Call</b><span><a class="inline" href="tel:+6564249400">+65 6424 9400</a>, weekdays 9am to 6pm.</span></div></li>
    <li><div><b>New to FCBC?</b><span><a class="inline" href="mailto:connectwithus@fcbc.org.sg">connectwithus@fcbc.org.sg</a> or the {ext(RESPOND, "I've Responded form", "inline")}.</span></div></li>
    <li><div><b>WhatsApp updates</b><span>{ext("https://fcbc.sg/WAEng", "English channel", "inline")} and {ext("https://fcbc.sg/WAChi", "Chinese channel", "inline")}.</span></div></li>
    <li><div><b>Church office</b><span>12 Tai Seng Street, #04-01A Luxasia Building, Singapore 534118.</span></div></li>
  </ul>
</div></section>'''
    page("contact.html", "Contact", contact)

    page("404.html", "Page not found", phead("This page isn't here", "But you're welcome at FCBC this weekend.", "worship-hands.jpg", "70% 40%") +
         f'<section class="sec"><div class="wrap center"><div class="row-actions c">{cta("Plan your visit", "btn red lg")}<a class="btn line lg" href="index.html">Go to the homepage</a></div></div></section>')

    # ================= extras =================
    pages = [p.name for p in OUT.glob("*.html") if p.name != "404.html"]
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE}{'' if p == 'index.html' else p}</loc></url>\n" for p in sorted(pages)) + "</urlset>\n")
    subprocess.run(["convert", str(OUT / "img" / "heart.png"), "-resize", "64x64", "-background", "white", "-gravity", "center", "-extent", "64x64", str(OUT / "favicon.png")], check=True)
    subprocess.run(["convert", str(OUT / "img" / "worship-hands.jpg"), "-resize", "1200x630^", "-gravity", "center", "-extent", "1200x630", "-quality", "75", str(OUT / "og.jpg")], check=True)
    seen = list(dict.fromkeys(NEEDED))
    (HERE / "mockups" / "fcbc-needed.txt").write_text("Placeholders in the FCBC concept:\n" + "\n".join(f"- {n}" for n in seen) + "\n")
    return seen


CSS = r"""
:root{--red:#ED1F33;--red-ink:#D9142B;--ink:#151313;--text:#2a2626;--mute:#5f5858;--line:#e6e0dd;--paper:#fff;--cream:#f6f2ef;
--head:"Archivo","Arial Black",Arial,sans-serif;--body:"Inter",-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
--s1:8px;--s2:16px;--s3:24px;--s4:40px;--s5:64px;--s6:104px}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{font-family:var(--body);color:var(--text);background:var(--paper);font-size:18px;line-height:1.6;overflow-x:hidden}
img{display:block;max-width:100%;height:auto}
a{color:inherit;text-decoration:none}
:focus-visible{outline:3px solid var(--red-ink);outline-offset:3px;border-radius:4px}
.wrap{width:min(1200px,100% - 48px);margin:0 auto}
.narrow{max-width:780px}
.skip{position:absolute;left:-999px;top:8px;background:#fff;color:var(--ink);padding:10px 16px;z-index:100;font-weight:700}
.skip:focus{left:12px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
h1,h2,h3{font-family:var(--head);color:var(--ink);line-height:1.05;letter-spacing:-.02em;font-weight:900}
h2{font-size:clamp(30px,3.8vw,48px);max-width:22ch}
h3{font-size:24px;font-weight:700}
.sub{color:var(--mute);margin-top:var(--s2);max-width:60ch}
.body{margin-top:var(--s2);max-width:60ch}
.fine{font-size:16px;color:var(--mute);margin-top:var(--s2)}
.center{text-align:center}.center h2{margin:0 auto}.c{margin-left:auto;margin-right:auto;justify-content:center}
.needed{display:inline-block;background:#fff1a8;color:#4a3d00;border:1px dashed #b89a00;font:600 15px/1.4 ui-monospace,Menlo,monospace;padding:6px 10px;border-radius:4px}
/* buttons */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;font-weight:700;font-size:17px;padding:14px 24px;border-radius:999px;border:2px solid transparent;line-height:1.1;min-height:52px;transition:background .15s,transform .1s}
.btn:active{transform:translateY(1px)}
.btn svg{width:18px;height:18px;flex:none}
.btn.red{background:var(--red-ink);color:#fff}.btn.red:hover{background:#b40f22}
.btn.ghost{border-color:rgba(255,255,255,.7);color:#fff}.btn.ghost:hover{background:rgba(255,255,255,.14)}
.btn.line{border-color:var(--ink);color:var(--ink)}.btn.line:hover{background:var(--ink);color:#fff}
.btn.white{background:#fff;color:var(--red-ink)}
.btn.lg{font-size:18px;padding:16px 28px;min-height:56px}
.btn.sm{font-size:15px;padding:10px 18px;min-height:44px}
.row-actions{display:flex;flex-wrap:wrap;align-items:center;gap:var(--s2) var(--s3);margin-top:var(--s4)}
.link{display:inline-flex;align-items:center;gap:8px;font-weight:700;color:var(--ink);padding:10px 0;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:6px;text-decoration-color:var(--line)}
.link:hover{text-decoration-color:var(--red)}
.link svg,.ar{width:18px;height:18px;color:var(--red-ink)}
.link.light{color:#fff;text-decoration-color:#555}.link.light svg{color:#fff}
a.inline{text-decoration:underline;text-underline-offset:3px;font-weight:600;display:inline-block;padding:4px 0}
/* bars */
.concept{background:#000;color:#bdb5b5;font-size:13px;text-align:center;padding:6px 16px}
.notice{background:var(--cream);color:var(--ink);font-size:15px;padding:10px 0;text-align:center;border-bottom:1px solid var(--line)}
/* header */
.hdr{position:sticky;top:0;z-index:50;background:#fff;border-bottom:1px solid var(--line)}
.hrow{display:flex;align-items:center;gap:var(--s3);height:76px}
.brand{display:flex;align-items:center;gap:10px;color:var(--ink);flex:none}
.brand img{width:34px}
.brand b{display:block;font-family:var(--head);font-weight:900;font-size:25px;line-height:1}
.brand small{display:block;font-size:11.5px;font-weight:600;color:var(--mute);margin-top:2px}
.brand.light{color:#fff}.brand.light small{color:#b5adad}
.nav{display:flex;gap:2px;margin-left:auto}
.nav a{font-weight:600;font-size:16px;padding:10px 14px;color:var(--ink);border-radius:6px}
.nav a:hover{background:var(--cream)}
.nav a[aria-current]{text-decoration:underline;text-decoration-color:var(--red);text-decoration-thickness:3px;text-underline-offset:8px}
.menu-btn{display:none;margin-left:auto;width:48px;height:48px;border:1px solid var(--line);background:#fff;border-radius:50%;cursor:pointer;flex-direction:column;align-items:center;justify-content:center;gap:6px}
.menu-btn span{display:block;width:20px;height:2px;background:var(--ink);transition:transform .2s}
.menu-btn[aria-expanded=true] span:first-child{transform:translateY(4px) rotate(45deg)}
.menu-btn[aria-expanded=true] span:last-child{transform:translateY(-4px) rotate(-45deg)}
.menu{position:fixed;inset:0;z-index:40;background:#fff;padding:150px 24px 32px;display:flex;flex-direction:column;justify-content:space-between;overflow:auto}
.menu[hidden]{display:none}
.menu nav a{display:block;font-family:var(--head);font-weight:900;font-size:32px;padding:10px 0;color:var(--ink);border-bottom:1px solid var(--line)}
.menu-foot{margin-top:var(--s4)}.menu-foot p{color:var(--mute);margin-top:var(--s2);font-size:16px}
/* hero */
.hero{position:relative;min-height:min(84vh,820px);background:#120706;color:#fff;display:flex;align-items:flex-end;overflow:hidden}
.hero-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:72% 30%}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,4,3,.88) 0%,rgba(10,4,3,.6) 42%,rgba(10,4,3,0) 72%)}
.hero-in{position:relative;z-index:2;padding:var(--s6) 0 var(--s5)}
.kicker{font-size:16px;font-weight:600;color:#f1e7e5;margin-bottom:var(--s2);display:flex;gap:10px;align-items:center}
.kicker:before{content:"";width:18px;height:17px;background:url(img/heart.png) center/contain no-repeat;flex:none}
.hero h1{color:#fff;font-size:clamp(46px,6.4vw,92px);line-height:.98;letter-spacing:-.035em;max-width:12ch}
.hero .lead{max-width:34em;margin-top:var(--s3);color:#f1e7e5;font-size:clamp(18px,1.6vw,21px)}
.hero .ctas{display:flex;flex-wrap:wrap;gap:12px;margin-top:var(--s4)}
/* proof strip */
.proof{border-bottom:1px solid var(--line)}
.plist{display:grid;grid-template-columns:repeat(4,1fr)}
.plist div{padding:var(--s4) var(--s3) var(--s4) 0}
.plist div+div{border-left:1px solid var(--line);padding-left:var(--s3)}
.plist b{display:block;font-family:var(--head);font-weight:900;font-size:30px;color:var(--ink);letter-spacing:-.02em}
.plist span{font-size:16px;color:var(--mute)}
/* sections */
section{scroll-margin-top:90px}
.sec{padding:var(--s6) 0}
.tint{background:var(--cream)}
.dark{background:var(--ink);color:#d9d1cf}.dark h2{color:#fff}.dark .sub{color:#c4bbb9}
.final{padding:var(--s6) 0}
/* service times list */
.tlist{list-style:none;margin-top:var(--s4);border-top:2px solid var(--ink)}
.tlist li{display:grid;grid-template-columns:70px 130px 200px 1fr;align-items:baseline;gap:var(--s2);padding:20px 0;border-bottom:1px solid var(--line)}
.tlist .d{font-weight:700;color:var(--mute);text-transform:uppercase;letter-spacing:.08em;font-size:15px}
.tlist .t{font-family:var(--head);font-weight:900;font-size:34px;color:var(--ink);letter-spacing:-.02em}
.tlist b{font-family:var(--head);font-size:24px;color:var(--ink)}
.tlist .n{color:var(--mute)}
/* steps */
.split{display:grid;grid-template-columns:1fr 1fr;gap:var(--s5);align-items:center}
.rimg{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:6px}
.rimg[src$="spm.jpg"]{aspect-ratio:auto}
.rimg.ph{background:var(--cream) url(img/heart.png) center/64px no-repeat;aspect-ratio:4/3;border:1px dashed #c9bfbb}
.hsteps{list-style:none;counter-reset:s;margin-top:var(--s3)}
.hsteps li{counter-increment:s;position:relative;padding:16px 0 16px 56px;border-bottom:1px solid var(--line)}
.hsteps li:before{content:counter(s);position:absolute;left:0;top:14px;width:38px;height:38px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;font:900 17px var(--head)}
.hsteps b{color:var(--ink)}
.stepno{font-family:var(--head);font-weight:900;font-size:64px;line-height:1;color:var(--red-ink);margin-bottom:var(--s2)}
/* quote */
.quote{margin-top:var(--s3);font-family:var(--head);font-size:clamp(22px,2.4vw,30px);line-height:1.3;color:var(--ink);border-left:6px solid var(--red-ink);padding:6px 0 6px var(--s3);max-width:34em}
.verse{font-family:var(--head);font-weight:700;font-size:clamp(22px,2.4vw,30px);line-height:1.3;color:var(--ink);border-left:6px solid var(--red-ink);padding-left:var(--s3);margin-top:var(--s5)}
.split .verse{margin-top:0}
.verse cite{display:block;margin-top:12px;font:600 16px var(--body);color:var(--mute);font-style:normal}
/* sermons */
.lgrid{display:grid;grid-template-columns:1.6fr 1fr;gap:var(--s3);margin-top:var(--s4)}
.lside{display:grid;gap:var(--s2);align-content:start}
.scard{display:flex;flex-direction:column;gap:12px}
.sthumb{position:relative;display:block;border-radius:6px;overflow:hidden;aspect-ratio:16/9;background:#222}
.sthumb img{width:100%;height:100%;object-fit:cover}
.play{position:absolute;left:12px;bottom:12px;width:44px;height:44px;border-radius:50%;background:#fff;color:var(--ink);display:grid;place-items:center}
.play svg{width:18px;height:18px}
.smeta{display:flex;flex-direction:column;gap:2px}
.smeta b{font-family:var(--head);font-weight:700;font-size:19px;color:var(--ink);line-height:1.25}
.dark .smeta b{color:#fff}
.smeta .tag{font-size:14px;color:var(--mute)}.dark .smeta .tag{color:#b5adad}
.scard.big .smeta b{font-size:28px}
.scard:hover b{text-decoration:underline;text-underline-offset:4px}
.lside .scard{flex-direction:row;align-items:center}
.lside .sthumb{width:44%;flex:none}
.lside .play{width:34px;height:34px;left:8px;bottom:8px}
.photorow{display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:var(--s2);margin-top:var(--s4)}
.photorow img{width:100%;height:340px;object-fit:cover;border-radius:6px}
.photorow img:last-child{object-position:72% 50%}
/* lists with lines */
.mlist{list-style:none;margin-top:var(--s4);border-top:2px solid var(--ink)}
.mlist li{border-bottom:1px solid #d9d0cc}
.mlist a,.mlist li>div{display:grid;grid-template-columns:minmax(200px,320px) 1fr 24px;gap:var(--s3);align-items:baseline;padding:22px 0}
.mlist li>div{grid-template-columns:minmax(180px,260px) 1fr}
.mlist li>div .link{grid-column:2;padding:4px 0}
.mlist b{font-family:var(--head);font-size:22px;color:var(--ink)}
.mlist span{color:var(--mute)}
.mlist a:hover b{text-decoration:underline;text-decoration-color:var(--red);text-underline-offset:5px}
.mlist .ar{align-self:center}
.who{margin-top:12px;font-weight:600;color:var(--mute)}
/* forty */
.forty{background:var(--red-ink);color:#fff;padding:var(--s6) 0;overflow:hidden}
.fortyin{display:grid;grid-template-columns:auto 1fr;gap:var(--s5);align-items:center}
.big40{font-family:var(--head);font-weight:900;font-size:clamp(150px,20vw,300px);line-height:.8;letter-spacing:-.06em}
.forty h2{color:#fff}.forty p{margin-top:var(--s2);max-width:44ch}
/* page head */
.phead{padding:var(--s5) 0;border-bottom:1px solid var(--line)}
.phin{display:grid;grid-template-columns:1.1fr 1fr;gap:var(--s5);align-items:center}
.phead h1{font-size:clamp(40px,5vw,72px);letter-spacing:-.035em;line-height:1}
.phead .lead{margin-top:var(--s3);color:var(--mute);font-size:20px;max-width:34em}
.phimg{width:100%;aspect-ratio:16/11;object-fit:cover;border-radius:6px}
/* visit */
.loc{display:grid;grid-template-columns:1fr 1fr;gap:var(--s4);padding:var(--s4) 0;border-top:2px solid var(--ink)}
.loc:first-child{margin-top:var(--s4)}
.locinfo p{color:var(--mute);margin-top:6px}
.flag{background:#fff;border-left:4px solid var(--red-ink);padding:10px 14px;margin-top:var(--s2) !important;color:var(--ink) !important;font-size:16px}
.ttable{width:100%;border-collapse:collapse;margin:var(--s3) 0;font-size:17px}
.ttable th,.ttable td{text-align:left;padding:12px 10px 12px 0;border-bottom:1px solid var(--line);vertical-align:top}
.ttable th{font-weight:700;color:var(--ink);width:30%}
.ttable td span{color:var(--mute);font-size:15px}
.clubs{margin-top:var(--s3)}
.loc dl{display:grid;grid-template-columns:auto 1fr;gap:4px 14px;margin-bottom:var(--s3);font-size:16px}
.loc dt{font-weight:700;color:var(--ink)}.loc dd{color:var(--mute)}
.map{width:100%;min-height:320px;height:100%;border:0;border-radius:6px;background:var(--cream)}
.faq{margin-top:var(--s4);border-top:2px solid var(--ink)}
.faq details{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;list-style:none;font-family:var(--head);font-weight:700;font-size:21px;color:var(--ink);padding:20px 40px 20px 0;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";position:absolute;right:4px;top:14px;font-size:30px;color:var(--red-ink);font-weight:400}
.faq details[open] summary:after{content:"−"}
.faq p{padding:0 0 22px;color:var(--text);max-width:60ch}
/* watch */
.filters{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:var(--s4)}
.chip{font:600 16px var(--body);padding:10px 18px;border-radius:999px;border:1px solid #cfc6c2;background:#fff;color:var(--ink);cursor:pointer;min-height:44px}
.chip[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
.sgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:var(--s4) var(--s3)}
.sitem[hidden]{display:none}
/* about */
.timeline{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:var(--s4) var(--s3);margin-top:var(--s4)}
.timeline li{border-top:3px solid var(--ink);padding-top:var(--s2)}
.timeline b{font-family:var(--head);font-weight:900;font-size:36px;color:var(--ink)}
.timeline p{color:var(--mute);margin-top:6px;font-size:17px}
/* footer */
.ftr{background:var(--ink);color:#b5adad;padding:var(--s5) 0 var(--s4);font-size:16px}
.fgrid{display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr;gap:var(--s4)}
.fbrand p{margin-top:var(--s2);max-width:34ch}
.ftr h2{font:700 14px var(--body);letter-spacing:.1em;text-transform:uppercase;color:#fff;margin-bottom:10px}
.ftr .fgrid a:not(.brand){display:block;padding:7px 0;color:#e0d8d6}
.ftr a:hover{color:#fff}
.soc{display:flex;flex-wrap:wrap;gap:10px;margin-top:var(--s3)}
.soc a{border:1px solid #4a4242;border-radius:999px;padding:10px 16px !important;font-weight:600;color:#fff !important;display:inline-block !important}
.fbot{display:flex;flex-wrap:wrap;gap:12px 28px;border-top:1px solid #2f2929;margin-top:var(--s5);padding-top:var(--s3);font-size:15px}
.fbot a{color:#e0d8d6;padding:4px 0}
.dock{display:none}
/* tablet */
@media(max-width:1080px){.nav{display:none}.menu-btn{display:flex}.hcta{margin-left:auto}.menu-btn{margin-left:0}.plist{grid-template-columns:1fr 1fr}.plist div:nth-child(3){border-left:0;padding-left:0}.plist div:nth-child(n+3){border-top:1px solid var(--line)}.timeline{grid-template-columns:1fr 1fr}.sgrid{grid-template-columns:1fr 1fr}.loc{grid-template-columns:1fr}.fgrid{grid-template-columns:1fr 1fr}.tlist li{grid-template-columns:60px 120px 1fr}.tlist .n{grid-column:3}}
/* phone */
@media(max-width:760px){
 body{font-size:17px}
 :root{--s4:32px;--s5:44px;--s6:64px}
 .wrap{width:calc(100% - 32px)}
 .hrow{height:64px;gap:10px}.brand small{display:none}.hcta{display:none}.menu-btn{margin-left:auto}
 .menu{padding-top:130px}
 .hero{min-height:auto}
 .hero-img{height:56%;object-position:62% 18%}
 .hero:after{background:linear-gradient(0deg,#120706 46%,rgba(18,7,6,.55) 62%,rgba(18,7,6,0) 78%)}
 .hero-in{padding:270px 0 var(--s5)}
 .kicker{font-size:15px}
 .hero .ctas .btn{flex:1 1 100%}
 .plist{grid-template-columns:1fr 1fr}.plist div{padding:20px 12px 20px 0}.plist div+div{padding-left:12px}.plist b{font-size:22px}.plist span{font-size:14.5px}
 .tlist li{grid-template-columns:52px 1fr;gap:2px 12px;padding:16px 0}.tlist .t{font-size:28px}.tlist b{grid-column:2;font-size:20px}.tlist .n{grid-column:2;font-size:16px}
 .split,.phin,.lgrid,.fortyin,.sgrid,.timeline{grid-template-columns:1fr}
 .split{gap:var(--s4)}
 .photorow{grid-template-columns:1fr 1fr}.photorow img{height:180px}.photorow img:first-child{grid-column:1/-1;height:220px}
 .mlist a{grid-template-columns:1fr 24px;gap:4px 12px}.mlist a span{grid-column:1}.mlist .ar{grid-row:1/3;grid-column:2}
 .mlist li>div{grid-template-columns:1fr;gap:4px}.mlist li>div .link{grid-column:1}
 .fortyin{gap:8px}.big40{font-size:140px}
 .phead{padding:var(--s4) 0}.phead .lead{font-size:18px}
 .row-actions .btn{flex:1 1 100%}
 .fgrid{grid-template-columns:1fr 1fr;gap:var(--s3)}.fbrand{grid-column:1/-1}
 .dock{display:block;position:fixed;left:12px;right:12px;bottom:12px;z-index:45;transform:translateY(150%);transition:transform .25s}
 .dock.show{transform:none}.dock .btn{width:100%;box-shadow:0 8px 24px rgba(0,0,0,.25)}
 .ftr{padding-bottom:110px}
}

/* micro-interactions: small feedback when people hover, tap or open things */
@media(prefers-reduced-motion:no-preference){
 .btn{transition:background .2s,color .2s,box-shadow .2s,transform .15s}
 .btn:hover{transform:translateY(-2px);box-shadow:0 8px 20px rgba(0,0,0,.14)}
 .btn:active{transform:translateY(0) scale(.98);box-shadow:none}
 .btn svg,.link svg,.mlist .ar{transition:transform .2s}
 .btn:hover svg,.link:hover svg,.mlist a:hover .ar{transform:translateX(4px)}
 .link{transition:text-decoration-color .2s}
 .sthumb img{transition:transform .5s cubic-bezier(.2,.7,.2,1)}
 .scard:hover .sthumb img{transform:scale(1.04)}
 .play{transition:transform .2s,background .2s}
 .scard:hover .play{transform:scale(1.12);background:var(--red-ink);color:#fff}
 .mlist a{transition:background .2s,padding .2s}
 .mlist a:hover{background:rgba(255,255,255,.7);padding-left:12px;padding-right:12px}
 .faq summary:after{transition:transform .25s}
 .faq details[open] summary:after{transform:rotate(180deg)}
 .faq details[open] p{animation:reveal .3s ease-out}
 .menu:not([hidden]){animation:reveal .25s ease-out}
 .chip{transition:background .2s,color .2s,border-color .2s}
 .nav a{transition:background .2s}
 .soc a{transition:background .2s,border-color .2s}.soc a:hover{background:#2a2424;border-color:#777}
 @keyframes reveal{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
}
.plist div{min-width:0}
@media(max-width:360px){.plist b{font-size:19px}.plist span{font-size:14px}}
@media(prefers-reduced-motion:reduce){*{transition:none !important;scroll-behavior:auto !important}}
"""

JS = r"""
(function(){
  var btn=document.querySelector('.menu-btn'),menu=document.getElementById('menu');
  function setMenu(open){
    btn.setAttribute('aria-expanded',open);btn.setAttribute('aria-label',open?'Close menu':'Open menu');
    menu.hidden=!open;document.body.style.overflow=open?'hidden':'';
    if(open){var h=document.querySelector('.hdr');menu.style.paddingTop=(h.getBoundingClientRect().bottom+24)+'px';var a=menu.querySelector('a');a&&a.focus();}
  }
  btn&&btn.addEventListener('click',function(){setMenu(btn.getAttribute('aria-expanded')!=='true')});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&menu&&!menu.hidden){setMenu(false);btn.focus();}});
  menu&&menu.addEventListener('click',function(e){if(e.target.closest('a'))setMenu(false)});
  var dock=document.querySelector('.dock'),top=document.querySelector('.hero,.phead'),fin=document.querySelector('.final,.ftr');
  function dk(){if(!dock)return;var past=window.scrollY>(top?top.offsetTop+top.offsetHeight:300);
    var nearEnd=fin&&fin.getBoundingClientRect().top<window.innerHeight;var show=past&&!nearEnd;
    dock.classList.toggle('show',show);dock.setAttribute('aria-hidden',!show);dock.querySelectorAll('a').forEach(function(a){a.tabIndex=show?0:-1});}
  window.addEventListener('scroll',dk,{passive:true});dk();
  var chips=document.querySelectorAll('.chip');
  chips.forEach(function(c){c.addEventListener('click',function(){
    var f=c.getAttribute('data-filter');
    chips.forEach(function(x){x.setAttribute('aria-pressed',x===c)});
    var calm=window.matchMedia('(prefers-reduced-motion: reduce)').matches;document.querySelectorAll('.sitem').forEach(function(it){it.hidden=!(f==='All'||it.getAttribute('data-lang')===f);if(!it.hidden&&!calm&&it.animate)it.animate([{opacity:0,transform:'translateY(6px)'},{opacity:1,transform:'none'}],{duration:280,easing:'ease-out'});});
  })});
})();
"""

if __name__ == "__main__":
    needed = build()
    print("built", sorted(p.name for p in OUT.glob("*.html")))
    print("NEEDED:", *needed, sep="\n - ")
