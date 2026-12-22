"""Concept website for Faith Community Baptist Church (FCBC), Singapore.

A fresh design (not the earlier template): full-bleed worship photography, FCBC red,
bold Archivo headings and Inter text. Facts come from FCBC's current website
(www.app.fcbc.org.sg, checked 22 Dec 2026) and their official YouTube channel (@fcbcsg).

Run: python3 build_fcbc_site.py   ->   mockups/fcbc/
"""
from pathlib import Path
import json
import shutil

HERE = Path(__file__).parent
OUT = HERE / "mockups" / "fcbc"
SRC = HERE / "sources" / "fcbc"
BASE = "https://www.fcbc.org.sg/"
YT = "https://www.youtube.com/@fcbcsg"
SOC = [("Instagram", "https://www.instagram.com/fcbcsg/"), ("Facebook", "https://www.facebook.com/fcbcsg"), ("YouTube", YT)]

NAV = [("visit.html", "Visit"), ("watch.html", "Watch"), ("next-steps.html", "Next steps"), ("ministries.html", "Ministries"), ("about.html", "About"), ("give.html", "Give")]

VENUES = {
    "tc": ("Touch Centre", "3 Marine Parade Central, Singapore 449409", "Marine Parade MRT (Thomson-East Coast Line)", "15, 31, 36, 43, 47, 48, 134, 135, 196, 197", "Touch+Centre+3+Marine+Parade+Central+Singapore+449409", "locations_tc.jpg"),
    "suntec": ("Suntec Convention Centre", "1 Raffles Boulevard, Level 3, Nicoll Room, Singapore 039593", "Esplanade, Promenade or City Hall MRT", "36, 97, 106, 111, 133, 502, 518, 857", "Suntec+Singapore+Convention+Centre+1+Raffles+Boulevard", "locations_suntec.jpg"),
    "bm": ("Blk 162 Bukit Merah Central", "162 Bukit Merah Central, Singapore 150162 (next to Gateway Theatre)", "Redhill MRT", "14, 16M, 147, 196, 197, 855, 961", "162+Bukit+Merah+Central+Singapore+150162", "blk162_0.jpg"),
}

SERMONS = [  # official YouTube channel, newest first (Christmas series "A Son is Given")
    ("lSddDPRNCd8", "A Son is Given: Everlasting Father", "God's love given", "English"),
    ("rOuFOL-eJ6c", "A Son is Given: Mighty God", "God's strength given", "English"),
    ("2dIFuSafHXo", "A Son is Given: Wonderful Counsellor", "God's help given", "English"),
    ("0OscNooMjlk", "A Son is Given: Immanuel", "God's presence given", "English"),
    ("ew2zUepxKeo", "Good News", "", "English"),
    ("-7w3yM1t7sI", "Book of James: Practical Faith", "Faith in action", "English"),
    ("o6C16BkmWus", "A Heart to Serve", "", "English"),
    ("N5cLrWmxDbg", "天赐一子 A Son is Given: Everlasting Father", "", "Bilingual"),
    ("mkPsfj6xvjU", "Life in Christ", "", "Youth"),
    ("k4iR9iREcu4", "There is Still Room", "", "Youth"),
    ("Rd_WgiBeAM8", "我的故事，在基督里", "", "Hokkien"),
    ("zvvu9qnm4mY", "Made for Community", "", "English"),
]

DESC = {
    "index.html": "FCBC is a church family in Singapore since 1986. Weekend services in English, Bilingual, Youth and Hokkien at Touch Centre, Marine Parade and Suntec.",
    "visit.html": "Plan your visit to FCBC: weekend service times, Touch Centre, Suntec and Bukit Merah locations, directions and GKidz for children.",
    "watch.html": "Watch the latest FCBC sermons in English, Bilingual, Youth and Hokkien.",
    "next-steps.html": "Take your next step at FCBC: join a cell group, attend an Encounter Weekend and get baptised.",
    "ministries.html": "FCBC ministries: GKidz, Youth, Chinese, Hokkien, Special People Ministry, Worship and Missions.",
    "about.html": "About Faith Community Baptist Church: our story since 1986, our mission and our leaders.",
    "give.html": "Give to FCBC with Scan & Pay at services, online, or by GIRO.",
    "contact.html": "Contact FCBC: email info@fcbc.org.sg or call +65 6424 9400, weekdays 9am to 6pm.",
    "404.html": "Page not found.",
}
TITLES = {"index.html": "The place to be"}


def ext(url, text, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a href="{url}"{c} rel="noopener">{text}</a>'


ARROW = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>'


def logo(light=False):
    return f'<a class="brand{" light" if light else ""}" href="index.html" aria-label="FCBC home"><img src="img/heart.png" alt="" width="34" height="32"><span><b>FCBC</b><small>Faith Community Baptist Church</small></span></a>'


def page(fname, title, body, active="", dark_header=True):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == active else ""}>{t}</a>' for h, t in NAV)
    canon = BASE + ("" if fname == "index.html" else fname)
    full_title = f"{title} | FCBC" if fname != "index.html" else "FCBC | The place to be"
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
<meta name="theme-color" content="#111010">
<link rel="icon" href="favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800;900&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="style.css">{jsonld}
</head>
<body class="{'over' if dark_header else ''}">
<a class="skip" href="#main">Skip to content</a>
<div class="concept" role="region" aria-label="About this concept">Concept redesign for FCBC. Not the official website.</div>
<div class="notice" role="region" aria-label="Announcement"><div class="wrap">Christmas weekends: all services are at <b>Touch Centre</b> throughout December (no Suntec). <a href="visit.html#times">Service times</a></div></div>
<header class="hdr"><div class="wrap hrow">
  {logo()}
  <nav class="nav" aria-label="Main">{nav}</nav>
  <a class="btn sm red hcta" href="visit.html">Plan a visit</a>
  <button class="menu-btn" aria-expanded="false" aria-controls="menu" aria-label="Open menu"><span></span><span></span></button>
</div></header>
<div class="menu" id="menu" hidden>
  <nav aria-label="Mobile">{''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)}<a href="contact.html">Contact</a></nav>
  <div class="menu-foot"><a class="btn red" href="visit.html">Plan a visit</a><p>Sat 7.30pm English · Sun 10am Bilingual<br>Touch Centre, Marine Parade</p></div>
</div>
<main id="main">{body}</main>
<footer class="ftr"><div class="wrap">
  <div class="fgrid">
    <div class="fbrand">{logo(True)}<p>A church family in Singapore since 1986. Part of the LoveSingapore movement and the G12 cell church movement.</p>
      <div class="soc">{''.join(ext(u, n) for n, u in SOC)}</div></div>
    <div><h2>Visit</h2><a href="visit.html#times">Service times</a><a href="visit.html#locations">Locations</a><a href="visit.html#gkidz">GKidz</a><a href="contact.html">Contact us</a></div>
    <div><h2>Grow</h2><a href="next-steps.html#cell">Find a cell group</a><a href="next-steps.html#encounter">Encounter Weekend</a><a href="next-steps.html#baptism">Baptism</a><a href="ministries.html">Ministries</a></div>
    <div><h2>FCBC</h2><a href="watch.html">Sermons</a><a href="about.html">Our story</a><a href="give.html">Give</a>{ext("https://www.fcbc.org.sg/zh", "中文")}</div>
  </div>
  <div class="fbot"><span>Church office: 12 Tai Seng Street, #04-01A Luxasia Building, Singapore 534118</span><a href="tel:+6564249400">+65 6424 9400</a><a href="mailto:info@fcbc.org.sg">info@fcbc.org.sg</a></div>
</div></footer>
<div class="dock" aria-hidden="true"><a class="btn red" href="visit.html" tabindex="-1">Plan a visit</a><a class="btn line" href="watch.html" tabindex="-1">Watch</a></div>
<script src="app.js" defer></script>
</body></html>"""
    (OUT / fname).write_text(html)


def phead(kicker, title, lead, img, pos="center"):
    return f'''<section class="phead"><img src="img/{img}" alt="" style="object-position:{pos}" fetchpriority="high"><div class="wrap">
<p class="eyebrow">{kicker}</p><h1>{title}</h1><p class="lead">{lead}</p></div></section>'''


def sermon_card(vid, title, sub, lang, big=False):
    return f'''<a class="scard{' big' if big else ''}" href="https://www.youtube.com/watch?v={vid}" rel="noopener">
<span class="sthumb"><img src="img/yt_{vid}.jpg" alt=""><span class="play">{PLAY}</span></span>
<span class="smeta"><span class="tag">{lang} service</span><b>{title}</b>{f"<span>{sub}</span>" if sub else ""}</span></a>'''


def mapframe(key):
    v = VENUES[key]
    return f'<iframe class="map" title="Map to {v[0]}" src="https://maps.google.com/maps?q={v[4]}&z=16&output=embed" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>'


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "img").mkdir(parents=True)
    for f in SRC.iterdir():
        shutil.copy(f, OUT / "img" / f.name)
    (OUT / "style.css").write_text(CSS)
    (OUT / "app.js").write_text(JS)

    # ---------------- HOME ----------------
    services = [
        ("Saturday", "2.30pm", "Hokkien", "Touch Centre"),
        ("Saturday", "5.00pm", "Youth", "Touch Centre · ages 13 to 19"),
        ("Saturday", "7.30pm", "English", "Touch Centre &amp; Suntec · with GKidz"),
        ("Sunday", "10.00am", "Bilingual", "Touch Centre &amp; Suntec · with GKidz"),
    ]
    svc = "".join(f'<div class="svc"><span class="day">{d}</span><span class="time">{t}</span><b>{n}</b><span class="where">{w}</span></div>' for d, t, n, w in services)
    home = f'''
<section class="hero">
  <img class="hero-img" src="img/worship-hands.jpg" alt="A worship leader sings with her hand raised" fetchpriority="high">
  <div class="wrap hero-in">
    <p class="eyebrow light">Faith Community Baptist Church · Since 1986</p>
    <h1>The place<br>to be.</h1>
    <p class="lead">One church family, worshipping every weekend in English, Chinese, Hokkien and for youth, at Touch Centre in Marine Parade and at Suntec.</p>
    <div class="ctas"><a class="btn red lg" href="visit.html">Plan your visit {ARROW}</a><a class="btn ghost lg" href="watch.html">{PLAY}Watch online</a></div>
  </div>
</section>

<section class="weekend" id="weekend" aria-labelledby="wk"><div class="wrap">
  <div class="sechead"><div><p class="eyebrow">Join us this weekend</p><h2 id="wk">Four services. One family.</h2></div><a class="link" href="visit.html">Times, locations &amp; directions {ARROW}</a></div>
  <div class="svcs">{svc}</div>
  <p class="fine">GKidz runs alongside the English and Bilingual services for children from 18 months to 12 years. Doors open 20 to 30 minutes before each service.</p>
</div></section>

<section class="latest" aria-labelledby="lt"><div class="wrap">
  <div class="sechead"><div><p class="eyebrow">Latest message</p><h2 id="lt">A Son is Given</h2><p class="sub">Our Christmas series on the names of Jesus in Isaiah 9:6.</p></div><a class="link" href="watch.html">All sermons {ARROW}</a></div>
  <div class="lgrid">{sermon_card(*SERMONS[0], big=True)}<div class="lside">{"".join(sermon_card(*s) for s in SERMONS[1:4])}</div></div>
</div></section>

<section class="mosaic" aria-labelledby="mz"><div class="wrap">
  <div class="mtext"><p class="eyebrow light">Life at FCBC</p><h2 id="mz">Encounter God.<br>Find your people.</h2><p>FCBC has been a cell church since 1988. In a cell group you'll pray, share life and grow in faith with people who care about you.</p><a class="btn red" href="next-steps.html#cell">Find a cell group {ARROW}</a></div>
  <div class="mgrid">
    <img src="img/worship-duo.jpg" alt="Two worship leaders singing on stage" class="m1">
    <img src="img/dscf0487.jpg" alt="Young people worshipping together at a youth service" class="m2">
    <img src="img/worship-blue.jpg" alt="A worship leader singing passionately" class="m3">
    <img src="img/dscf6981.jpg" alt="A group of young people smiling together" class="m4">
  </div>
</div></section>

<section class="steps" aria-labelledby="ns"><div class="wrap">
  <div class="sechead"><div><p class="eyebrow">Your next step</p><h2 id="ns">Wherever you are, start here.</h2></div></div>
  <ol class="stepgrid">
    <li><span class="n">01</span><h3>Come to a service</h3><p>Join us on a Saturday evening or Sunday morning. Our welcome team will help you find your way.</p><a class="link" href="visit.html">Plan a visit {ARROW}</a></li>
    <li><span class="n">02</span><h3>Join a cell group</h3><p>Small groups are the heart of FCBC. Tell us about you and we will connect you to one.</p><a class="link" href="next-steps.html#cell">Find a cell {ARROW}</a></li>
    <li><span class="n">03</span><h3>Encounter Weekend</h3><p>A weekend to experience God's forgiveness, inner healing and the filling of the Holy Spirit.</p><a class="link" href="next-steps.html#encounter">Learn more {ARROW}</a></li>
    <li><span class="n">04</span><h3>Get baptised</h3><p>Take the step of faith and become part of the FCBC family through baptism.</p><a class="link" href="next-steps.html#baptism">How to get baptised {ARROW}</a></li>
  </ol>
</div></section>

<section class="gens" aria-labelledby="gn"><div class="wrap">
  <div class="sechead"><div><p class="eyebrow">For every generation</p><h2 id="gn">There's a place for you.</h2></div><a class="link" href="ministries.html">All ministries {ARROW}</a></div>
  <div class="gcards">
    <a class="gcard" href="ministries.html#gkidz"><img src="img/dsc_8218.jpg" alt=""><span><b>GKidz</b>Children, 18 months to 12 years</span></a>
    <a class="gcard" href="ministries.html#youth"><img src="img/dscf0487.jpg" alt=""><span><b>Youth</b>Ages 13 to 19 · Saturdays 5pm</span></a>
    <a class="gcard" href="ministries.html#chinese"><img src="img/img_5497.jpg" alt=""><span><b>Chinese &amp; Hokkien</b>Bilingual Sundays · Hokkien Saturdays</span></a>
    <a class="gcard" href="ministries.html#worship"><img src="img/worship-blue.jpg" alt=""><span><b>Worship</b>Over 200 volunteers serving</span></a>
  </div>
</div></section>

<section class="forty" aria-labelledby="ft"><div class="wrap fortyin">
  <div class="big40" aria-hidden="true">40</div>
  <div><p class="eyebrow light">1986 – 2026</p><h2 id="ft">Faithful then.<br>Faithful now.</h2><p>This year FCBC celebrated 40 years of God's faithfulness: from a young church in 1986 to a family that serves Singapore and the nations.</p>
  <div class="stats"><div><b>5</b>congregations</div><div><b>3</b>locations</div><div><b>200+</b>worship volunteers</div><div><b>2014</b>FCBC Sendai planted</div></div>
  <div class="ctas"><a class="btn red" href="https://www.youtube.com/watch?v=oPZT3lWGhOE" rel="noopener">{PLAY}Watch the 40th anniversary service</a><a class="btn ghost" href="about.html">Our story</a></div></div>
</div></section>

<section class="split2"><div class="wrap s2">
  <a class="s2card" href="ministries.html#missions"><img src="img/howtocontribute_0.jpg" alt=""><span><p class="eyebrow light">Serve the nations</p><b>Missions &amp; G12</b>From Timor-Leste to FCBC Sendai in Japan.</span></a>
  <a class="s2card" href="https://fcbc.sg/volunteer" rel="noopener"><img src="img/dsc06954.jpg" alt=""><span><p class="eyebrow light">Serve with us</p><b>Volunteer</b>From worship and production to GKidz, there is a place for you to serve.</span></a>
</div></section>

<section class="visit"><div class="wrap vin">
  <div><p class="eyebrow">We saved you a seat</p><h2>Plan your first visit</h2><p>Touch Centre, 3 Marine Parade Central. Nearest MRT: Marine Parade on the Thomson-East Coast Line.</p>
  <div class="ctas"><a class="btn red" href="visit.html">Plan a visit {ARROW}</a>{ext("https://www.google.com/maps/dir/?api=1&destination=" + VENUES["tc"][4], "Get directions", "btn line")}</div></div>
  <img src="img/hosts-screen.jpg" alt="Service hosts welcoming the congregation">
</div></section>'''
    page("index.html", "Home", home)

    # ---------------- VISIT ----------------
    rows = [
        ("tc", [("Saturday", "2.30pm – 4.00pm", "Hokkien"), ("Saturday", "5.00pm – 6.40pm", "Youth"), ("Saturday", "7.30pm – 9.30pm", "English + GKidz"), ("Sunday", "10.00am – 12.00pm", "Bilingual + GKidz")]),
        ("suntec", [("Saturday", "7.30pm – 9.30pm", "English + GKidz"), ("Sunday", "10.00am – 12.00pm", "Bilingual + GKidz")]),
        ("bm", [("Saturday", "2.50pm – 4.30pm", "Mint (for people with special needs and caregivers)"), ("Sunday", "10.00am – 12.00pm", "Deaf")]),
    ]
    times = ""
    locs = ""
    for key, rs in rows:
        v = VENUES[key]
        note = '<p class="tagnote">No Suntec services in December. All services are at Touch Centre.</p>' if key == "suntec" else ""
        times += f'<div class="tcard"><h3>{v[0]}</h3>{note}<table><tbody>' + "".join(f"<tr><th scope=row>{d}</th><td>{t}</td><td>{n}</td></tr>" for d, t, n in rs) + "</tbody></table></div>"
        locs += f'''<article class="loc" id="{key}"><div class="loctext"><img src="img/{v[5]}" alt="{v[0]}"><div><h3>{v[0]}</h3><p>{v[1]}</p>
<dl><dt>MRT</dt><dd>{v[2]}</dd><dt>Bus</dt><dd>{v[3]}</dd></dl>
<div class="ctas">{ext("https://www.google.com/maps/dir/?api=1&destination=" + v[4], "Get directions " + ARROW, "btn red sm")}</div></div></div>{mapframe(key)}</article>'''
    visit = phead("Plan a visit", "We'd love to meet you.", "Whether you're new to church or looking for a church home, here's everything you need for your first weekend at FCBC.", "worship-blue.jpg", "60% 30%") + f'''
<section class="block" id="times"><div class="wrap">
  <div class="sechead"><div><p class="eyebrow">Service times</p><h2>Every weekend</h2></div></div>
  <div class="tgrid">{times}</div>
</div></section>
<section class="block tint"><div class="wrap">
  <div class="sechead"><div><p class="eyebrow">What to expect</p><h2>Your first weekend</h2></div></div>
  <ol class="stepgrid">
    <li><span class="n">01</span><h3>Arrive early</h3><p>Doors open 20 to 30 minutes before each service. Our welcome team will direct you on-site.</p></li>
    <li><span class="n">02</span><h3>Check in your kids</h3><p>GKidz registration closes 5 minutes after the service starts, so come a little early if you're bringing children.</p></li>
    <li><span class="n">03</span><h3>Worship and the Word</h3><p>Services run about two hours, with live worship, a message from the Bible and a time of ministry at the altar.</p></li>
    <li><span class="n">04</span><h3>Let us know you came</h3><p>Fill in the I've Responded form and we'll help you get connected.</p>{ext("https://fcbc.sg/iveresponded", "I've Responded form " + ARROW, "link")}</li>
  </ol>
</div></section>
<section class="block" id="gkidz"><div class="wrap split">
  <img class="rimg" src="img/dsc_8218.jpg" alt="Children and leaders having fun at a GKidz event">
  <div><p class="eyebrow">GKidz</p><h2>Bringing children?</h2><p>GKidz runs during the Saturday 7.30pm English and Sunday 10am Bilingual services at both Touch Centre and Suntec. No tickets needed.</p>
  <ul class="clubs"><li><b>David Club</b>18 months to 4 years</li><li><b>Timothy Club</b>5 to 9 years</li><li><b>Barnabas Club</b>10 to 12 years</li></ul>
  <p class="fine">Children from 18 months to 4 years will have a quick hand, foot and mouth check before admission.</p></div>
</div></section>
<section class="block tint" id="locations"><div class="wrap">
  <div class="sechead"><div><p class="eyebrow">Locations</p><h2>Find us</h2></div></div>
  {locs}
</div></section>'''
    page("visit.html", "Plan a visit", visit, "visit.html")

    # ---------------- WATCH ----------------
    tabs = ["All", "English", "Bilingual", "Youth", "Hokkien"]
    watch = phead("Watch", "Sermons &amp; services", "Catch up on recent messages from our English, Bilingual, Youth and Hokkien services.", "img_5497.jpg") + f'''
<section class="block"><div class="wrap">
  <div class="filters" role="group" aria-label="Filter by service">{"".join(f'<button type="button" class="chip" data-filter="{t}" aria-pressed="{"true" if t == "All" else "false"}">{t}</button>' for t in tabs)}</div>
  <div class="sgrid">{"".join(f'<div class="sitem" data-lang="{s[3]}">{sermon_card(*s)}</div>' for s in SERMONS)}</div>
  <div class="center">{ext(YT, "More on our YouTube channel " + ARROW, "btn red")}</div>
</div></section>'''
    page("watch.html", "Watch", watch, "watch.html")

    # ---------------- NEXT STEPS ----------------
    nsteps = phead("Next steps", "Grow in faith, together.", "At FCBC, every believer is invited to grow as a disciple of Jesus and to make disciples.", "dscf6981.jpg") + f'''
<section class="block" id="cell"><div class="wrap split">
  <div><p class="eyebrow">Step 1</p><h2>Join a cell group</h2><p>FCBC has been a cell church since 1988 and a G12 cell church since 2002. A cell group is a small community where you can pray, study the Bible and do life together.</p>
  <div class="ctas">{ext("https://www.fcbc.org.sg/pastoral-care/join-a-cell-group", "Find me a cell group " + ARROW, "btn red")}</div></div>
  <img class="rimg" src="img/dscf6981.jpg" alt="Young people in a cell group">
</div></section>
<section class="block tint" id="encounter"><div class="wrap split rev">
  <img class="rimg" src="img/worship-hands.jpg" alt="Worship during a service">
  <div><p class="eyebrow">Step 2</p><h2>Encounter Weekend</h2><p>A weekend set apart to meet God. Experience repentance and the assurance of salvation, receive inner healing, be freed from past bondages and be filled with the Holy Spirit.</p>
  <div class="ctas">{ext("https://www.fcbc.org.sg/equipping/equipping-schedule", "See the equipping schedule " + ARROW, "btn red")}</div>
  <p class="fine">Questions? Email equip_admin@fcbc.org.sg</p></div>
</div></section>
<section class="block" id="baptism"><div class="wrap split">
  <div><p class="eyebrow">Step 3</p><h2>Get baptised</h2>
  <ol class="plain"><li>Fill in the membership application form and email it to membership@fcbc.org.sg.</li><li>Attend a New Members' and Baptism Class (Sunday, 1pm to 4pm, lunch provided).</li><li>Be baptised at a scheduled Baptism Service at Touch Centre.</li></ol>
  <div class="ctas">{ext("https://www.fcbc.org.sg/pastoral-care/baptism", "Baptism schedule and forms " + ARROW, "btn red")}</div></div>
  <blockquote class="verse">"Therefore go and make disciples of all nations, baptising them in the name of the Father and of the Son and of the Holy Spirit."<cite>Matthew 28:19</cite></blockquote>
</div></section>
<section class="block tint"><div class="wrap">
  <div class="sechead"><div><p class="eyebrow">Keep growing</p><h2>Equipping classes</h2></div></div>
  <div class="cards3">
    <div class="card"><h3>Bible Study Made Easy</h3><p>Learn how the Bible fits together and how to study it using Observation, Interpretation and Application.</p></div>
    <div class="card"><h3>Hearing the Voice of God</h3><p>Discover that everyone can hear God speak, and practise listening to Him.</p></div>
    <div class="card"><h3>Old &amp; New Testament overviews</h3><p>Courses that walk through the big story of Scripture and the promise of the Messiah.</p></div>
  </div>
  <div class="card wide"><h3>Churchwide prayer meeting</h3><p>Every Wednesday at 8pm.</p></div>
</div></section>'''
    page("next-steps.html", "Next steps", nsteps, "next-steps.html")

    # ---------------- MINISTRIES ----------------
    def mrow(id_, kicker, title, text, img, alt, extra="", rev=False):
        return f'''<section class="block{' tint' if rev else ''}" id="{id_}"><div class="wrap split{' rev' if rev else ''}">
{'<img class="rimg" src="img/' + img + '" alt="' + alt + '">' if rev else ''}<div><p class="eyebrow">{kicker}</p><h2>{title}</h2>{text}{extra}</div>{'' if rev else '<img class="rimg" src="img/' + img + '" alt="' + alt + '">'}
</div></section>'''
    mins = phead("Ministries", "A place for every generation.", "From toddlers to seniors, in English, Chinese, Hokkien and sign language.", "hosts-screen.jpg") + \
        mrow("gkidz", "Children · Pastor Cheong Pui Leng", "GKidz", "<p>GKidz raises God-fearing children of excellent character who can influence their communities and beyond. Clubs meet during the weekend English and Bilingual services: David Club (18 months to 4 years), Timothy Club (5 to 9) and Barnabas Club (10 to 12).</p>", "dsc_8218.jpg", "GKidz children and leaders", f'<div class="ctas">{ext("https://fcbc.sg/gkidzvolunteer", "Volunteer with GKidz " + ARROW, "link")}</div>') + \
        mrow("youth", "Ages 13 to 19 · Pastor Charmaine Cheong", "Youth", '<p>Building generations of youths empowered by an extraordinary God to transform the world for Christ. Our culture: Encounter God, Empower Youth, Engage Community, Enjoy Family.</p><p class="fine">Saturdays, 5pm at Touch Centre.</p><blockquote class="verse sm">"Let no one despise your youth, but be an example to the believers."<cite>1 Timothy 4:12</cite></blockquote>', "youth_staff.jpg", "The FCBC Youth pastoral team", rev=True) + \
        mrow("chinese", "Pastor Eugene Tan", "Chinese &amp; Hokkien", "<p>Our Chinese Ministry began in 1993 and today worships together at the Bilingual service every Sunday at 10am, with locals and friends from China, Taiwan, Hong Kong, Indonesia and Malaysia.</p><p>The Hokkien service started in 2000 with 30 people and has grown to around 600. It meets on Saturdays at 2.30pm at Touch Centre, with bus pick-ups available.</p>", "img_5497.jpg", "A bilingual service at Touch Centre") + \
        mrow("spm", "Since 1989", "Special People Ministry", "<p>An inclusive community where the deaf and people with disabilities have the freedom to worship God and grow in their gifts. The Deaf service meets on Sundays at 10am and Mint (Minds in Christ) on Saturdays at 2.50pm, at Blk 162 Bukit Merah Central.</p>", "spm.jpg", "Special People Ministry members and volunteers", rev=True) + \
        mrow("worship", "Pastor Cheryl Tan &amp; Pastor Roger Lee", "Worship", "<p>Worship is a lifestyle of devotion and unending praise to God. Our Worship Ministry has over 200 volunteer musicians, vocalists, dancers, production crew and chorale members.</p>", "worship-duo.jpg", "Worship leaders on stage") + \
        mrow("missions", "G12 &amp; Missions", "Serve the nations", "<p>Since 2002 FCBC has been part of the G12 movement. Join a short-term mission trip, the year-long Gideonite programme, or serve through prayer and giving. In 2014 FCBC planted FCBC Sendai in Japan, led by Pastors Caleb and Christina Chan.</p>", "howtocontribute_0.jpg", "A mission team teaching a class", f'<div class="ctas">{ext("https://www.fcbc.org.sg/g12-and-missions/participating-g12-mission-trips", "Join a mission trip " + ARROW, "link")}</div>', rev=True)
    page("ministries.html", "Ministries", mins, "ministries.html")

    # ---------------- ABOUT ----------------
    miles = [("1986", "FCBC is founded by Rev Lawrence Khong. FCBC volunteers begin the work of TOUCH Community Services."), ("1988", "FCBC becomes a cell group church."),
             ("1993", "Touch Centre, our first celebration centre, opens in Marine Parade."), ("2002", "FCBC becomes a G12 cell church."),
             ("2003", "943 baptisms, the most in any one year in FCBC's history."), ("2014", "FCBC Sendai is planted in Japan."),
             ("2019", "Senior Pastor Daniel Khong and Deputy Senior Pastor Serene Tang take up the leadership of FCBC."), ("2026", "FCBC celebrates 40 years of God's faithfulness.")]
    about = phead("About FCBC", "Our story.", "Faith Community Baptist Church was founded in 1986 to preach the gospel, build the church, serve the nations and bless society.", "dsc06954.jpg") + f'''
<section class="block"><div class="wrap">
  <div class="sechead"><div><p class="eyebrow">Our mission</p><h2>Why we exist</h2></div></div>
  <div class="mission"><div><b>01</b>To preach the gospel</div><div><b>02</b>To build the church</div><div><b>03</b>To serve the nations</div><div><b>04</b>To bless society</div></div>
</div></section>
<section class="block tint"><div class="wrap">
  <div class="sechead"><div><p class="eyebrow">Leadership</p><h2>Our leaders</h2></div></div>
  <div class="leaders">
    <div class="card"><p class="eyebrow">Senior Pastor</p><h3>Daniel Khong</h3></div>
    <div class="card"><p class="eyebrow">Deputy Senior Pastor</p><h3>Serene Tang</h3></div>
    <div class="card"><p class="eyebrow">Apostolic Overseers</p><h3>Apostle Lawrence Khong &amp; Rev Dr Nina Khong</h3><p>Founded FCBC in 1986 and led the church until 2019.</p></div>
  </div>
</div></section>
<section class="block"><div class="wrap">
  <div class="sechead"><div><p class="eyebrow">Milestones</p><h2>40 years of faithfulness</h2></div></div>
  <ol class="timeline">{"".join(f"<li><b>{y}</b><p>{t}</p></li>" for y, t in miles)}</ol>
</div></section>
<section class="block tint" id="touch"><div class="wrap split">
  <div><p class="eyebrow">Bless society</p><h2>TOUCH Community Services</h2><p>In 1986, FCBC volunteers started caring for latchkey children. That work became TOUCH Community Services, registered in 1992 as a charity and Institution of Public Character, which serves the needy and strengthens families across Singapore.</p>
  <p>FCBC is also part of the LoveSingapore movement, an alliance of churches united to bless Singapore and the nations.</p></div>
  <img class="rimg" src="img/dsc06954.jpg" alt="Worship at a weekend service">
</div></section>'''
    page("about.html", "About", about, "about.html")

    # ---------------- GIVE ----------------
    give = phead("Give", "Generosity changes lives.", "Your tithes and offerings help FCBC preach the gospel, build the church, serve the nations and bless society.", "worship-duo.jpg") + f'''
<section class="block"><div class="wrap">
  <div class="cards3">
    <div class="card"><h2>At a service</h2><p>Scan the Scan &amp; Pay QR code shown on screen during the service with your bank's app.</p></div>
    <div class="card"><h2>Online, any time</h2><p>Give during the week at fcbc.org.sg/offering.</p>{ext("https://www.fcbc.org.sg/offering", "Give online " + ARROW, "link")}</div>
    <div class="card"><h2>By GIRO</h2><p>Set up a regular tithe or missions faith pledge by interbank GIRO.</p>{ext("https://fcbc.org.sg/sites/default/files/210608_giro_application_form_-_tithe.pdf", "Tithe GIRO form " + ARROW, "link")}{ext("https://fcbc.org.sg/sites/default/files/210608_giro_application_form_-_missions_faith_pledge.pdf", "Missions pledge GIRO form " + ARROW, "link")}</div>
  </div>
  <blockquote class="verse center">"Each of you should give what you have decided in your heart to give, not reluctantly or under compulsion, for God loves a cheerful giver."<cite>2 Corinthians 9:7</cite></blockquote>
</div></section>'''
    page("give.html", "Give", give, "give.html")

    # ---------------- CONTACT ----------------
    contact = phead("Contact", "We're here for you.", "Have a question, need prayer or want to get connected? Reach out.", "host-red.jpg", "50% 25%") + f'''
<section class="block"><div class="wrap">
  <div class="cards3">
    <div class="card"><h2>Email</h2><p><a class="inline" href="mailto:info@fcbc.org.sg">info@fcbc.org.sg</a></p><p class="fine">Please include your name, your question and your team pastor if you're a member.</p></div>
    <div class="card"><h2>Call</h2><p><a class="inline" href="tel:+6564249400">+65 6424 9400</a></p><p class="fine">Weekdays, 9am to 6pm.</p></div>
    <div class="card"><h2>New to FCBC?</h2><p><a class="inline" href="mailto:connectwithus@fcbc.org.sg">connectwithus@fcbc.org.sg</a></p><p class="fine">Or fill in the {ext("https://fcbc.sg/iveresponded", "I've Responded form", "inline")}.</p></div>
  </div>
  <div class="cards3">
    <div class="card"><h2>Church office</h2><p>12 Tai Seng Street, #04-01A Luxasia Building, Singapore 534118</p></div>
    <div class="card"><h2>WhatsApp updates</h2><p>{ext("https://fcbc.sg/WAEng", "English channel", "inline")} · {ext("https://fcbc.sg/WAChi", "Chinese channel", "inline")}</p></div>
    <div class="card"><h2>Follow us</h2><p class="soc dark">{''.join(ext(u, n) for n, u in SOC)}</p></div>
  </div>
</div></section>'''
    page("contact.html", "Contact", contact)

    # ---------------- 404 ----------------
    page("404.html", "Page not found", phead("Error 404", "This page isn't here.", "But you're always welcome at FCBC.", "worship-hands.jpg", "70% 40%") + f'<section class="block"><div class="wrap center"><div class="ctas" style="justify-content:center"><a class="btn red" href="index.html">Go home</a><a class="btn line" href="visit.html">Plan a visit</a></div></div></section>')

    # ---------------- extras ----------------
    pages = [p.name for p in OUT.glob("*.html") if p.name != "404.html"]
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE}{'' if p == 'index.html' else p}</loc></url>\n" for p in sorted(pages)) + "</urlset>\n")
    import subprocess
    subprocess.run(["convert", str(OUT / "img" / "heart.png"), "-resize", "64x64", "-background", "white", "-gravity", "center", "-extent", "64x64", str(OUT / "favicon.png")], check=True)
    subprocess.run(["convert", str(OUT / "img" / "worship-hands.jpg"), "-resize", "1200x630^", "-gravity", "center", "-extent", "1200x630", "-quality", "75", str(OUT / "og.jpg")], check=True)


CSS = r"""
:root{--red:#ED1F33;--red-ink:#D9142B;--red-soft:#ff6b77;--ink:#111010;--ink2:#1c1a1a;--text:#2b2727;--mute:#625b5b;--line:#e8e2df;--paper:#fff;--cream:#f7f3f0;
--head:"Archivo","Arial Black",Arial,sans-serif;--body:"Inter",-apple-system,"Segoe UI",Roboto,Arial,sans-serif;--r:18px}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{font-family:var(--body);color:var(--text);background:var(--paper);font-size:17px;line-height:1.6}
img{display:block;max-width:100%}
a{color:inherit;text-decoration:none}
:focus-visible{outline:3px solid var(--red);outline-offset:3px;border-radius:6px}
.wrap{width:min(1240px,100% - 40px);margin:0 auto}
.skip{position:absolute;left:-999px;top:8px;background:#fff;color:var(--ink);padding:10px 16px;border-radius:8px;z-index:100;font-weight:600}
.skip:focus{left:12px}
h1,h2,h3{font-family:var(--head);color:var(--ink);line-height:1.02;letter-spacing:-.02em}
h2{font-size:clamp(34px,4.6vw,60px);font-weight:900}
h3{font-size:22px;font-weight:800;letter-spacing:-.01em}
.eyebrow{font-family:var(--body);font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--mute);margin-bottom:14px;display:flex;align-items:center;gap:8px}
.eyebrow:before{content:"";width:14px;height:13px;flex:none;background:url(img/heart.png) center/contain no-repeat}
.eyebrow.light{color:#d9d1cf}
.lead{font-size:clamp(18px,1.6vw,21px);line-height:1.55}
.sub{color:var(--mute);margin-top:12px;max-width:560px}
.fine{font-size:15px;color:var(--mute);margin-top:18px}
.center{text-align:center;margin-top:40px}
/* buttons */
.btn{display:inline-flex;align-items:center;gap:10px;font-weight:700;font-size:16px;padding:15px 24px;border-radius:999px;border:2px solid transparent;transition:transform .15s,background .15s;line-height:1.1;min-height:48px}
.btn:hover{transform:translateY(-1px)}
.btn svg{width:18px;height:18px;flex:none}
.btn.red{background:var(--red-ink);color:#fff}.btn.red:hover{background:#b80f22}
.btn.ghost{border-color:rgba(255,255,255,.55);color:#fff}.btn.ghost:hover{background:rgba(255,255,255,.12)}
.btn.line{border-color:var(--ink);color:var(--ink)}.btn.line:hover{background:var(--ink);color:#fff}
.btn.lg{font-size:17px;padding:18px 28px}
.btn.sm{font-size:15px;padding:11px 18px;min-height:44px}
.ctas{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}
.link{display:inline-flex;align-items:center;gap:8px;font-weight:700;color:var(--ink);padding:6px 0;text-decoration:underline;text-decoration-color:var(--line);text-underline-offset:5px;text-decoration-thickness:2px}
.link:hover{text-decoration-color:var(--red)}
.link svg{color:var(--red-ink)}
.link svg,.ar{width:18px;height:18px;transition:transform .15s}
.link:hover svg{transform:translateX(3px)}
a.inline{text-decoration:underline;text-underline-offset:3px;font-weight:600;display:inline-block;padding:3px 0}
/* bars */
.concept{background:#000;color:#bdb5b5;font-size:12.5px;text-align:center;padding:6px 16px}
.notice{background:var(--cream);color:var(--ink);border-bottom:1px solid var(--line);font-size:14.5px;padding:9px 0;text-align:center}
.notice a{text-decoration:underline;text-underline-offset:3px;font-weight:700;margin-left:6px;display:inline-block;padding:2px 0}
/* header */
.hdr{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.96);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.hrow{display:flex;align-items:center;gap:24px;height:76px}
.brand{display:flex;align-items:center;gap:10px;color:var(--ink);flex:none}
.brand img{width:34px;height:auto}
.brand b{display:block;font-family:var(--head);font-weight:900;font-size:25px;letter-spacing:-.02em;line-height:1}
.brand small{display:block;font-size:11px;font-weight:600;color:var(--mute);letter-spacing:.01em;margin-top:2px}
.brand.light{color:#fff}.brand.light small{color:#b5adad}
.nav{display:flex;gap:4px;margin-left:auto}
.nav a{font-weight:600;font-size:15.5px;padding:10px 14px;border-radius:999px;color:var(--ink)}
.nav a:hover,.nav a[aria-current]{background:var(--cream)}
.nav a[aria-current]{color:var(--red-ink)}
.menu-btn{display:none;margin-left:auto;width:48px;height:48px;border:0;background:var(--cream);border-radius:50%;cursor:pointer;flex-direction:column;align-items:center;justify-content:center;gap:6px}
.menu-btn span{display:block;width:20px;height:2px;background:var(--ink);transition:.2s}
.menu-btn[aria-expanded=true] span:first-child{transform:translateY(4px) rotate(45deg)}
.menu-btn[aria-expanded=true] span:last-child{transform:translateY(-4px) rotate(-45deg)}
.menu{position:fixed;inset:0;top:0;z-index:40;background:var(--ink);color:#fff;padding:150px 24px 32px;display:flex;flex-direction:column;justify-content:space-between;overflow:auto}
.menu[hidden]{display:none}
.menu nav a{display:block;font-family:var(--head);font-weight:800;font-size:36px;padding:8px 0;letter-spacing:-.02em}
.menu-foot p{color:#b5adad;margin-top:18px;font-size:15px}
/* hero */
.hero{position:relative;min-height:min(88vh,860px);background:#120706;color:#fff;display:flex;align-items:flex-end;overflow:hidden}
.hero-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:72% 30%}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,4,3,.85) 0%,rgba(10,4,3,.55) 40%,rgba(10,4,3,0) 70%),linear-gradient(0deg,rgba(10,4,3,.6),rgba(10,4,3,0) 40%)}
.hero-in{position:relative;z-index:2;padding:120px 0 90px}
.hero h1{color:#fff;font-size:clamp(64px,10vw,150px);font-weight:900;line-height:.9;letter-spacing:-.045em}
.hero .lead{max-width:560px;margin-top:26px;color:#eee5e3}
/* sections */
section{scroll-margin-top:90px}
.block{padding:96px 0}
.tint{background:var(--cream)}
.sechead{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;margin-bottom:44px;flex-wrap:wrap}
.weekend{padding:90px 0 70px}
.svcs{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.svc{border:1px solid var(--line);border-radius:var(--r);padding:26px 24px;display:flex;flex-direction:column;gap:4px;transition:border-color .2s}
.svc:hover{border-color:var(--red)}
.svc .day{font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--mute)}
.svc .time{font-family:var(--head);font-weight:900;font-size:44px;color:var(--ink);letter-spacing:-.03em;line-height:1.1}
.svc b{font-size:20px;color:var(--ink);font-family:var(--head);font-weight:800}
.svc .where{font-size:15px;color:var(--mute)}
.latest{padding:70px 0 100px}
.lgrid{display:grid;grid-template-columns:1.6fr 1fr;gap:24px}
.lside{display:grid;gap:16px}
.scard{display:flex;flex-direction:column;gap:12px}
.sthumb{position:relative;display:block;border-radius:14px;overflow:hidden;aspect-ratio:16/9;background:#222}
.sthumb img{width:100%;height:100%;object-fit:cover;transition:transform .4s}
.scard:hover .sthumb img{transform:scale(1.04)}
.play{position:absolute;left:14px;bottom:14px;width:46px;height:46px;border-radius:50%;background:var(--red-ink);color:#fff;display:grid;place-items:center}
.play svg{width:20px;height:20px}
.smeta{display:flex;flex-direction:column;gap:2px}
.smeta b{font-family:var(--head);font-weight:800;font-size:19px;color:var(--ink);line-height:1.2}
.smeta span{color:var(--mute);font-size:15px}
.smeta .tag{font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}
.scard.big .smeta b{font-size:28px}
.scard.big .play{width:64px;height:64px;left:20px;bottom:20px}
.lside .scard{flex-direction:row;align-items:center}
.lside .sthumb{width:46%;flex:none}
.lside .play{width:36px;height:36px;left:10px;bottom:10px}
.lside .play svg{width:16px;height:16px}
.lside .smeta b{font-size:17px}
.mosaic{background:var(--ink);color:#d9d1cf;padding:110px 0}
.mosaic .wrap{display:grid;grid-template-columns:1fr 1.25fr;gap:60px;align-items:center}
.mosaic h2{color:#fff}
.mtext p:not(.eyebrow){margin-top:20px;max-width:440px}
.mgrid{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:220px 220px;gap:14px}
.mgrid img{width:100%;height:100%;object-fit:cover;border-radius:16px}
.mgrid .m1{grid-row:span 2;object-position:72% 50%}
.mgrid .m3{display:none}
.steps{padding:100px 0}
.stepgrid{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.stepgrid li{background:var(--paper);border:1px solid var(--line);border-radius:var(--r);padding:28px 24px;display:flex;flex-direction:column;gap:10px}
.tint .stepgrid li{border-color:transparent}
.stepgrid .n{font-family:var(--head);font-weight:900;font-size:15px;color:var(--mute)}
.stepgrid p{color:var(--mute);font-size:16px;flex:1}
.gens{padding:20px 0 100px}
.gcards{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.gcard{position:relative;border-radius:var(--r);overflow:hidden;aspect-ratio:3/4;color:#fff;background:#222}
.gcard img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .5s}
.gcard:hover img{transform:scale(1.05)}
.gcard:after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.82),rgba(0,0,0,0) 60%)}
.gcard span{position:absolute;left:22px;right:22px;bottom:22px;z-index:2;font-size:15px;color:#eee}
.gcard b{display:block;font-family:var(--head);font-size:26px;font-weight:900;color:#fff;letter-spacing:-.02em}
.forty{background:var(--red-ink);color:#fff;padding:100px 0;overflow:hidden}
.fortyin{display:grid;grid-template-columns:auto 1fr;gap:60px;align-items:center}
.big40{font-family:var(--head);font-weight:900;font-size:clamp(160px,22vw,320px);line-height:.8;letter-spacing:-.06em;color:#fff}
.forty h2{color:#fff}
.forty p:not(.eyebrow){margin-top:18px;max-width:520px;color:#fff}
.forty .eyebrow.light{color:#fff}
.forty .eyebrow:before{filter:brightness(0) invert(1)}
.stats{display:flex;flex-wrap:wrap;gap:16px 44px;margin-top:30px;padding-top:26px;border-top:1px solid rgba(255,255,255,.35)}
.stats div{color:#fff;font-size:15px}
.stats b{display:block;font-family:var(--head);font-weight:900;font-size:40px;line-height:1;letter-spacing:-.03em}
.forty .btn.red{background:#fff;color:var(--red-ink)}
.split2{padding:16px 0}
.s2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.s2card{position:relative;border-radius:var(--r);overflow:hidden;min-height:380px;display:flex;align-items:flex-end;color:#e9e1df;background:#222}
.s2card img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .5s}
.s2card:hover img{transform:scale(1.04)}
.s2card:after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,0,0,.85),rgba(0,0,0,.05) 70%)}
.s2card span{position:relative;z-index:2;padding:30px;max-width:460px}
.s2card b{display:block;font-family:var(--head);font-weight:900;font-size:32px;color:#fff;letter-spacing:-.02em;margin-bottom:6px}
.visit{padding:110px 0}
.vin{display:grid;grid-template-columns:1fr 1fr;gap:60px;align-items:center}
.vin p:not(.eyebrow){margin-top:18px;color:var(--mute);max-width:460px}
.vin img{border-radius:var(--r);width:100%;aspect-ratio:4/3;object-fit:cover}
/* page head */
.phead{position:relative;background:#120706;color:#fff;padding:150px 0 80px;overflow:hidden}
.phead img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.5}
.phead:after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(10,4,3,.85),rgba(10,4,3,.2))}
.phead .wrap{position:relative;z-index:2}
.phead .eyebrow{color:#e9e1df}
.phead h1{color:#fff;font-size:clamp(48px,7vw,96px);font-weight:900;letter-spacing:-.04em;line-height:.95}
.phead .lead{max-width:640px;margin-top:22px;color:#eee5e3}
/* content */
.split{display:grid;grid-template-columns:1fr 1fr;gap:64px;align-items:center}
.split p:not(.eyebrow):not(.fine){margin-top:16px;color:var(--mute)}
.rimg{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:var(--r)}
.rimg[src$="spm.jpg"]{aspect-ratio:auto}
.tgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.tcard{background:var(--cream);border-radius:var(--r);padding:28px}
.tcard table{width:100%;border-collapse:collapse;margin-top:14px;font-size:15.5px}
.tcard th,.tcard td{text-align:left;padding:10px 8px 10px 0;border-top:1px solid #e3dbd7;vertical-align:top}
.tcard th{font-weight:700;color:var(--ink);width:28%}
.tcard td:last-child{font-weight:600;color:var(--ink)}
.tagnote{margin-top:10px;background:#fff;border-left:4px solid var(--red-ink);padding:8px 12px;font-size:14px;border-radius:6px}
.clubs{list-style:none;display:grid;gap:10px;margin-top:22px}
.clubs li{display:flex;justify-content:space-between;gap:12px;background:var(--cream);border-radius:12px;padding:14px 18px;color:var(--mute)}
.clubs b{color:var(--ink)}
.loc{display:grid;grid-template-columns:1fr 1.1fr;gap:28px;background:#fff;border-radius:var(--r);padding:24px;margin-bottom:20px;align-items:stretch}
.loctext{display:grid;grid-template-columns:150px 1fr;gap:20px;align-items:start}
.loctext img{border-radius:12px;aspect-ratio:1;object-fit:cover;width:100%}
.loc p{color:var(--mute);margin-top:6px}
.loc dl{display:grid;grid-template-columns:auto 1fr;gap:4px 14px;margin-top:14px;font-size:15px}
.loc dt{font-weight:700;color:var(--ink)}
.loc dd{color:var(--mute)}
.loc .ctas{margin-top:16px}
.map{width:100%;min-height:280px;height:100%;border:0;border-radius:12px;background:#eee}
.filters{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:32px}
.chip{font:600 15px var(--body);padding:10px 18px;border-radius:999px;border:1px solid var(--line);background:#fff;color:var(--ink);cursor:pointer;min-height:44px}
.chip[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
.sgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:28px 20px}
.sitem[hidden]{display:none}
.cards3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:16px}
.card{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:28px}
.tint .card{border-color:transparent}
.card p{color:var(--mute);margin-top:8px}
.card h2{font-size:22px;font-weight:800;letter-spacing:-.01em}
.card .link{margin-top:10px;display:flex}
.card.wide{margin-top:0}
.plain{margin:18px 0 0 20px;color:var(--mute);display:grid;gap:8px}
.verse{font-family:var(--head);font-weight:700;font-size:clamp(22px,2.4vw,30px);line-height:1.3;color:var(--ink);letter-spacing:-.01em;border-left:5px solid var(--red-ink);padding-left:24px}
.verse cite{display:block;margin-top:14px;font:600 15px var(--body);color:var(--red-ink);font-style:normal}
.verse.sm{font-size:20px;margin-top:22px}
.verse.center{text-align:center;border:0;padding:0;max-width:860px;margin:64px auto 0}
.mission{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.mission div{background:var(--ink);color:#fff;border-radius:var(--r);padding:30px 26px;font-family:var(--head);font-weight:800;font-size:26px;line-height:1.1;letter-spacing:-.02em;min-height:190px;display:flex;flex-direction:column;justify-content:space-between}
.mission b{color:var(--red-soft);font-size:15px}
.leaders{display:grid;grid-template-columns:1fr 1fr 1.4fr;gap:16px}
.leaders h3{font-size:26px}
.timeline{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.timeline li{border-top:3px solid var(--red-ink);padding-top:16px}
.timeline b{font-family:var(--head);font-weight:900;font-size:38px;color:var(--ink);letter-spacing:-.03em}
.timeline p{color:var(--mute);margin-top:6px;font-size:16px}
/* footer */
.ftr{background:var(--ink);color:#b5adad;padding:80px 0 36px;font-size:15.5px}
.fgrid{display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr;gap:40px}
.fbrand p{margin-top:18px;max-width:340px}
.ftr h2{font:700 13px var(--body);letter-spacing:.14em;text-transform:uppercase;color:#fff;margin-bottom:12px}
.ftr .fgrid a:not(.brand){display:block;padding:6px 0;color:#d9d1cf}
.ftr a:hover{color:#fff}
.soc{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}
.soc a{border:1px solid #3a3434;border-radius:999px;padding:9px 16px !important;font-weight:600;color:#fff !important;display:inline-block !important}
.soc.dark a{border-color:var(--line);color:var(--ink) !important;margin-top:4px}
.fbot{display:flex;flex-wrap:wrap;gap:12px 28px;border-top:1px solid #2c2727;margin-top:56px;padding-top:24px;font-size:14px}
.fbot a{color:#d9d1cf;padding:2px 0}
/* responsive */
@media(max-width:1080px){.nav{display:none}.menu-btn{display:flex}.hcta{margin-left:auto}.svcs,.stepgrid,.gcards,.mission,.timeline{grid-template-columns:1fr 1fr}.tgrid,.cards3,.sgrid{grid-template-columns:1fr 1fr}.leaders{grid-template-columns:1fr 1fr}.loc{grid-template-columns:1fr}.fgrid{grid-template-columns:1fr 1fr}}
@media(max-width:760px){
 body{font-size:16px}
 .wrap{width:calc(100% - 32px)}
 .hrow{height:66px;gap:10px}.brand small{display:none}.hcta{display:none}.menu-btn{margin-left:auto}
 .menu{padding-top:130px}
 .hero{min-height:auto;align-items:flex-end}
 .hero-img{object-position:62% 20%;height:62%}
 .hero:after{background:linear-gradient(0deg,#120706 42%,rgba(18,7,6,.6) 62%,rgba(18,7,6,0) 80%)}
 .hero-in{padding:300px 0 56px}
 .hero .ctas .btn{flex:1 1 100%;justify-content:center}
 .block,.weekend,.latest,.steps,.visit,.mosaic,.forty{padding:64px 0}
 .gens{padding:0 0 64px}
 .sechead{margin-bottom:28px}
 .svcs{grid-template-columns:1fr 1fr;gap:10px}.svc{padding:18px 16px}.svc .time{font-size:32px}.svc b{font-size:18px}
 .lgrid,.mosaic .wrap,.vin,.split,.s2,.fortyin,.tgrid,.cards3,.sgrid,.leaders,.stepgrid{grid-template-columns:1fr}
 .split{gap:32px}.split.rev > img{order:2}
 .mosaic .wrap{gap:36px}.mgrid{grid-template-rows:170px 170px;gap:10px}
 .gcards{grid-template-columns:1fr 1fr;gap:10px}.gcard b{font-size:20px}.gcard span{left:14px;right:14px;bottom:14px;font-size:13.5px}
 .fortyin{gap:10px}.big40{font-size:150px}
 .s2card{min-height:300px}.s2card b{font-size:26px}
 .mission{grid-template-columns:1fr 1fr}.mission div{font-size:20px;min-height:140px;padding:22px 18px}
 .timeline{grid-template-columns:1fr}
 .loctext{grid-template-columns:1fr}.loctext img{aspect-ratio:16/9}
 .loc{padding:16px}
 .phead{padding:110px 0 56px}
 .fgrid{grid-template-columns:1fr 1fr;gap:28px}.fbrand{grid-column:1/-1}
 .clubs li{flex-direction:column;gap:0}
}
.dock{display:none}
@media(max-width:760px){.dock{display:flex;gap:8px;position:fixed;left:12px;right:12px;bottom:12px;z-index:45;padding:8px;background:rgba(255,255,255,.96);backdrop-filter:blur(10px);border-radius:999px;box-shadow:0 8px 30px rgba(0,0,0,.18);transform:translateY(140%);transition:transform .25s}.dock.show{transform:none}.dock .btn{flex:1;justify-content:center;min-height:48px;padding:12px}.dock .btn.line{flex:.6}.ftr{padding-bottom:110px}}
@media(prefers-reduced-motion:reduce){*{transition:none !important;scroll-behavior:auto !important}}
"""

JS = r"""
(function(){
  var btn=document.querySelector('.menu-btn'),menu=document.getElementById('menu');
  function setMenu(open){
    btn.setAttribute('aria-expanded',open);btn.setAttribute('aria-label',open?'Close menu':'Open menu');
    menu.hidden=!open;document.body.style.overflow=open?'hidden':'';
    if(open){var h=document.querySelector('.hdr');menu.style.paddingTop=(h.getBoundingClientRect().bottom+28)+'px';var a=menu.querySelector('a');a&&a.focus();}
  }
  btn&&btn.addEventListener('click',function(){setMenu(btn.getAttribute('aria-expanded')!=='true')});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&menu&&!menu.hidden){setMenu(false);btn.focus();}});
  menu&&menu.addEventListener('click',function(e){if(e.target.closest('a'))setMenu(false)});
  var dock=document.querySelector('.dock'),hero=document.querySelector('.hero,.phead');
  function dk(){if(!dock)return;var show=window.scrollY>(hero?hero.offsetHeight:300);dock.classList.toggle('show',show);dock.setAttribute('aria-hidden',!show);dock.querySelectorAll('a').forEach(function(a){a.tabIndex=show?0:-1});}
  window.addEventListener('scroll',dk,{passive:true});dk();
  var chips=document.querySelectorAll('.chip');
  chips.forEach(function(c){c.addEventListener('click',function(){
    var f=c.getAttribute('data-filter');
    chips.forEach(function(x){x.setAttribute('aria-pressed',x===c)});
    document.querySelectorAll('.sitem').forEach(function(it){it.hidden=!(f==='All'||it.getAttribute('data-lang')===f)});
  })});
})();
"""

if __name__ == "__main__":
    build()
    print("built", sorted(p.name for p in OUT.glob("*.html")))
