"""Build a multi-page, Elevation-style concept website for Holy Trinity Church (Anglican).

Output: mockups/holy-trinity-church-full/ (index.html plus one page per menu item,
style.css, app.js, img/). Uses Holy Trinity's own logo, forest green, DM Sans and
the photos on their current site. Facts come from holytrinitychurch.org.sg
(checked Dec 2026). Unconfirmed details show a yellow "to confirm" tag.

Run: python3 build_htc_site.py
"""
from pathlib import Path
import shutil

HERE = Path(__file__).parent
OUT = HERE / "mockups" / "holy-trinity-church-full"
SRC_IMG = HERE / "mockups" / "holy-trinity-church" / "img"
TBC = '<span class="tbc">to confirm</span>'

# ---------- icons ----------
def icon(name):
    p = {
        "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
        "close": '<path d="M6 6l12 12M18 6L6 18"/>',
        "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
        "chev": '<path d="M9 6l6 6-6 6"/>',
        "left": '<path d="M15 6l-6 6 6 6"/>',
        "church": '<path d="M12 2v4M10 4h4M5 21V11l7-5 7 5v10M9 21v-5h6v5"/>',
        "screen": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
        "chinese": '<path d="M4 5h16M12 5v14M6 11h12M7 19h10"/>',
        "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
        "pin": '<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>',
        "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
        "car": '<path d="M5 16V11l2-4h10l2 4v5M3 16h18M7 19v-2M17 19v-2"/>',
        "train": '<rect x="6" y="3" width="12" height="13" rx="3"/><path d="M6 11h12M9 20l-2 2M15 20l2 2M9 16v2M15 16v2"/>',
        "child": '<circle cx="12" cy="6" r="2.5"/><path d="M8 21v-6l-2-4 6 1 6-1-2 4v6"/>',
        "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
        "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
        "play": '<path d="M8 5l11 7-11 7z"/>',
    }[name]
    return f'<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'


NAV_TOP = [("services.html", "Services"), ("groups.html", "Groups"), ("ministries.html", "Serve"), ("events.html", "Events"), ("about.html", "About")]
DRAWER = [
    ("Get started", [("plan-a-visit.html", "Plan a visit"), ("services.html", "Service times"), ("watch.html", "Watch online"), ("chinese.html", "华文堂 Chinese Congregation")]),
    ("Grow", [("groups.html", "Cell groups"), ("ministries.html", "Children, youth and young adults"), ("events.html", "Events")]),
    ("About", [("about.html", "Our story and vision"), ("about.html#team", "Our team"), ("contact.html", "Contact us")]),
    ("Optional extra", [("give.html", "Online giving (optional)")]),
]


def page(fname, title, body, active=""):
    top = "".join(f'<a href="{h}" class="{"on" if h == active else ""}">{t}</a>' for h, t in NAV_TOP)
    drawer = "".join(
        f'<div class="dgroup"><div class="dlabel">{g}</div>' + "".join(f'<a href="{h}">{t}{icon("chev")}</a>' for h, t in items) + "</div>"
        for g, items in DRAWER
    )
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Holy Trinity Church (concept)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&display=swap">
<link rel="stylesheet" href="style.css"></head>
<body>
<div class="concept">Concept website prepared for Holy Trinity Church. Not the official website. Photos and logo are from the church's current site.</div>
<div class="announce"><div class="wrap"><span><b>New here?</b> We'd love to save you a seat this Sunday.</span><a class="mini" href="plan-a-visit.html">Plan a visit</a></div></div>
<header class="top"><div class="wrap">
  <div class="left">
    <button class="iconbtn" data-open="drawer" aria-label="Open menu">{icon("menu")}</button>
    <a class="logo" href="index.html"><img src="img/logo.png" alt="Holy Trinity Church"></a>
    <a class="live" href="watch.html"><i></i>LIVE</a>
  </div>
  <button class="search" data-open="search">{icon("search")}<span>Search</span></button>
  <nav class="right">{top}<a class="btn sm" href="plan-a-visit.html">Plan a visit</a></nav>
  <button class="iconbtn only-m" data-open="search" aria-label="Search">{icon("search")}</button>
</div></header>

<div class="overlay" id="drawer" hidden>
  <aside class="drawer">
    <div class="dhead"><img src="img/logo.png" alt="Holy Trinity Church"><button class="iconbtn" data-close aria-label="Close menu">{icon("close")}</button></div>
    <a class="btn wide" href="plan-a-visit.html">Plan a visit</a>
    {drawer}
    <div class="dfoot">Sundays 9am &amp; 11am English · 9am 华语<br>1 Hamilton Road, Singapore 209175</div>
  </aside>
</div>

<div class="overlay" id="search" hidden>
  <div class="searchbox">
    <div class="sfield">{icon("search")}<input id="q" type="search" placeholder="Search Holy Trinity" autocomplete="off"><button class="iconbtn" data-close aria-label="Close search">{icon("close")}</button></div>
    <div id="results" class="results"></div>
  </div>
</div>

<main>{body}</main>

<footer class="foot"><div class="wrap">
  <div class="fgrid">
    <div><img class="flogo" src="img/logo.png" alt="Holy Trinity Church"><p>A caring community of believers in Jesus Christ our Lord and Saviour.</p></div>
    <div><b>Visit</b><a href="plan-a-visit.html">Plan a visit</a><a href="services.html">Service times</a><a href="contact.html">Contact us</a></div>
    <div><b>Connect</b><a href="groups.html">Cell groups</a><a href="ministries.html">Ministries</a><a href="events.html">Events</a></div>
    <div><b>Watch</b><a href="watch.html">Live and past sermons</a><a href="chinese.html">华文堂</a><a href="give.html">Online giving (optional)</a></div>
  </div>
  <div class="fbottom"><a href="{MAP_LINK}" target="_blank" rel="noopener">1 Hamilton Road, Singapore 209175</a><span>6296 5336</span><span class="soc"><a href="https://www.instagram.com/holytrinitychurch.sg/" target="_blank" rel="noopener">Instagram</a> · <a href="https://www.facebook.com/holytrinitychurch.org.sg/" target="_blank" rel="noopener">Facebook</a> · <a href="https://www.youtube.com/@anglicanathtcsingapore1347" target="_blank" rel="noopener">YouTube</a></span></div>
</div></footer>
<script src="app.js"></script>
</body></html>"""
    (OUT / fname).write_text(finalize(html, fname, HTC_CFG))


MAPQ = "Holy+Trinity+Church+1+Hamilton+Road+Singapore+209175"
MAP_EMBED = f"https://maps.google.com/maps?q={MAPQ}&z=16&output=embed"
MAP_LINK = f"https://www.google.com/maps/search/?api=1&query={MAPQ}"
DIR_LINK = "https://www.google.com/maps/dir/?api=1&destination=Holy+Trinity+Church+1+Hamilton+Road+Singapore+209175"


def mapblock(title="Find us", tint=False):
    return f'''<section class="block{' tint' if tint else ''}"><div class="wrap">
  <div class="rowhead"><div><h2>{title}</h2><p class="sub left">1 Hamilton Road, Singapore 209175 · Lavender or Bendemeer MRT</p></div><div class="ctas" style="margin-top:0"><a class="btn" href="{DIR_LINK}" target="_blank" rel="noopener">Get directions</a><a class="btn ghost" href="{MAP_LINK}" target="_blank" rel="noopener">Open in Google Maps</a></div></div>
  <div class="map"><iframe title="Map to Holy Trinity Church" src="{MAP_EMBED}" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
</div></section>'''


def hero_banner(kicker, title, sub, img):
    return f'''<section class="pagehero"><img src="img/{img}" alt=""><div class="wrap"><div class="kicker">{kicker}</div><h1>{title}</h1><p>{sub}</p></div></section>'''


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "img").mkdir(parents=True)
    for f in SRC_IMG.iterdir():
        shutil.copy(f, OUT / "img" / f.name)
    (OUT / "style.css").write_text(CSS + CHECKLIST_CSS)
    (OUT / "app.js").write_text(JS + CHECKLIST_JS)

    # ---------------- HOME ----------------
    slides = [
        ("youngadults.jpg", "Welcome to Holy Trinity Church", "A spiritual home for life's journey. Come as you are.", ("plan-a-visit.html", "Join us this Sunday"), ("watch.html", "Watch online")),
        ("net.jpg", "NET Youth", "Nurture. Empower. Transform. A place for young people to follow Jesus together.", ("ministries.html#youth", "Find out more"), ("services.html", "Service times")),
        ("kids.jpg", "Sunday School", "Kids learn God's Word every Sunday, at 9am in Chinese and 11am in English.", ("ministries.html#children", "For families"), ("plan-a-visit.html", "Plan a visit")),
    ]
    slides_html = "".join(
        f'''<div class="slide{' on' if i == 0 else ''}"><img src="img/{im}" alt=""><div class="cap"><div><h1>{h}</h1><p>{p}</p></div><div class="ctas"><a class="btn white" href="{a[0]}">{a[1]}{icon("chev")}</a><a class="btn glass" href="{b[0]}">{b[1]}</a></div></div></div>'''
        for i, (im, h, p, a, b) in enumerate(slides)
    )
    dots = "".join(f'<button class="dot{" on" if i == 0 else ""}" aria-label="Slide {i+1}"></button>' for i in range(len(slides)))
    exps = [
        ("church", "English services", "Sundays at 9am and 11am, at 1 Hamilton Road.", "services.html", "See service times"),
        ("chinese", "华文堂", "Chinese service, Sundays at 9am.", "chinese.html", "了解更多"),
        ("screen", "Watch online", "Join our English services live, every Sunday at 9am and 11am.", "watch.html", "Watch live"),
        ("heart", "Cell groups", "Grow in faith and friendship during the week.", "groups.html", "Find a group"),
    ]
    exp_html = "".join(f'<div class="exp">{icon(ic)}<h3>{t}</h3><p>{d}</p><a href="{h}">{l}{icon("chev")}</a></div>' for ic, t, d, h, l in exps)
    connect = [
        ("youth.jpg", "NET Youth", "ministries.html#youth"),
        ("youngadults.jpg", "Young Adults", "ministries.html#young-adults"),
        ("fellowship.jpg", "Cell Groups", "groups.html"),
        ("kids.jpg", "Children's Ministry", "ministries.html#children"),
        ("building.jpg", "Plan your first visit", "plan-a-visit.html"),
    ]
    conn_html = "".join(f'<a class="ccard" href="{h}"><div class="pic"><img src="img/{im}" alt=""></div><b>{t}</b><span>Learn more{icon("chev")}</span></a>' for im, t, h in connect)
    home = f'''
<section class="carousel" data-carousel>{slides_html}
  <button class="arrow prev" aria-label="Previous">{icon("left")}</button><button class="arrow next" aria-label="Next">{icon("chev")}</button>
  <div class="dots">{dots}</div>
</section>
<section class="block center"><div class="wrap">
  <h2>Find the right experience for you</h2>
  <p class="sub">Whether you join us in person or online, there's a place for you at Holy Trinity.</p>
  <div class="exps">{exp_html}</div>
</div></section>
<section class="block tint"><div class="wrap sermon">
  <div class="thumb"><img src="img/vicar.jpg" alt=""><a class="playbtn" href="watch.html" aria-label="Watch">{icon("play")}</a></div>
  <div><div class="kicker">Revd Adrian Chong, Acting Vicar</div><h2>Watch the latest sermon</h2><p class="sub left">Join our English services live every Sunday at 9am and 11am, or catch up on past sermons anytime.</p><div class="ctas"><a class="btn" href="watch.html">Watch sermon</a><a class="btn ghost" href="watch.html#past">Past sermons</a></div></div>
</div></section>
<section class="block"><div class="wrap">
  <div class="rowhead"><div><h2>Discover more ways to connect</h2><p class="sub left">No matter your age or stage of life, there's a community for you.</p></div><div class="scrollbtns"><button class="arrow small" data-scroll="-1" aria-label="Scroll left">{icon("left")}</button><button class="arrow small" data-scroll="1" aria-label="Scroll right">{icon("chev")}</button></div></div>
  <div class="hscroll" id="hscroll">{conn_html}</div>
</div></section>
<section class="block tint"><div class="wrap">
  <h2 class="c">A place for you and your family</h2>
  <p class="sub">Join a cell group, bring the kids along, and grow in faith together.</p>
  <div class="two">
    <a class="big" href="ministries.html#children"><img src="img/kids.jpg" alt=""><div><b>Children</b><span>Sunday School at 9am and 11am</span></div></a>
    <a class="big" href="ministries.html#youth"><img src="img/net.jpg" alt=""><div><b>NET Youth</b><span>Nurture. Empower. Transform.</span></div></a>
  </div>
</div></section>
''' + mapblock("Find us on Hamilton Road", tint=False) + f'''<section class="cta"><div class="wrap"><h2>We'd love to meet you</h2><p>1 Hamilton Road · Sundays 9am &amp; 11am English, 9am 华语</p><a class="btn white" href="plan-a-visit.html">Plan your visit{icon("chev")}</a></div></section>'''
    page("index.html", "Welcome", home)

    # ---------------- PLAN A VISIT ----------------
    visit = hero_banner("Plan a visit", "Your first Sunday at Holy Trinity", "Here's everything you need to know before you come. We can't wait to meet you.", "youngadults.jpg") + f'''
<section class="block"><div class="wrap facts">
  <div class="fact">{icon("clock")}<h3>When</h3><p>English services: Sundays 9am and 11am<br>Chinese service: Sundays 9am</p></div>
  <div class="fact">{icon("pin")}<h3>Where</h3><p>1 Hamilton Road<br>Singapore 209175</p></div>
  <div class="fact">{icon("train")}<h3>By MRT</h3><p>Nearest stations: Lavender and Bendemeer.</p></div>
  <div class="fact">{icon("car")}<h3>By car</h3><p>Public parking along Hamilton Road, Tyrwhitt Road and Horne Road.</p></div>
</div></section>''' + mapblock("Getting here", tint=False) + f'''
<section class="block tint"><div class="wrap">
  <h2 class="c">What to expect</h2>
  <div class="steps">
    <div><span>1</span><h3>Getting here</h3><p>Take the MRT to Lavender or Bendemeer, or park along Hamilton Road, Tyrwhitt Road or Horne Road.</p></div>
    <div><span>2</span><h3>Your children</h3><p>Sunday School runs at 9am in Chinese and 11am in English. A creche room is available for infants and toddlers.</p></div>
    <div><span>3</span><h3>Worship together</h3><p>Join us at 9am or 11am for our English services, or 9am for our Chinese service.</p></div>
    <div><span>4</span><h3>Stay connected</h3><p>After the service, we'd love to help you find a cell group for your stage of life.</p></div>
  </div>
</div></section>
<section class="block"><div class="wrap split">
  <div><h2>Let us know you're coming</h2><p class="sub left">Tell us a little about you and we'll have someone ready to welcome you.</p></div>
  <form class="form" data-form><label>Your name<input required></label><label>Email or phone<input required></label><label>Which service?<select><option>Sunday 9am English</option><option>Sunday 11am English</option><option>Sunday 9am 华语</option></select></label><label>Bringing children?<select><option>No</option><option>Yes</option></select></label><button class="btn" type="submit">Send</button><p class="thanks" hidden>Thank you! We look forward to seeing you on Sunday.</p></form>
</div></section>'''
    page("plan-a-visit.html", "Plan a visit", visit)

    # ---------------- SERVICES ----------------
    services = hero_banner("Service times", "Worship with us this Sunday", "Three services every Sunday, in English and Chinese.", "fellowship.jpg") + f'''
<section class="block"><div class="wrap svc">
  <div class="scard"><div class="time">9:00 AM</div><h3>English Service</h3><p>Worship and Bible teaching. Streamed live online.</p><a href="watch.html">Watch online{icon("chev")}</a></div>
  <div class="scard"><div class="time">11:00 AM</div><h3>English Service</h3><p>Worship and Bible teaching, with English Sunday School for kids. Streamed live online.</p><a href="ministries.html#children">Sunday School{icon("chev")}</a></div>
  <div class="scard"><div class="time">9:00 AM</div><h3>华文崇拜 Chinese Service</h3><p>Worship in Mandarin, with Chinese Sunday School for kids.</p><a href="chinese.html">了解更多{icon("chev")}</a></div>
</div></section>
<section class="block tint"><div class="wrap split">
  <div class="roundpic"><img src="img/building.jpg" alt="Holy Trinity Church"></div>
  <div><h2>1 Hamilton Road</h2><p class="sub left">Nearest MRT: Lavender and Bendemeer. Public parking along Hamilton, Tyrwhitt and Horne Road.</p><div class="ctas"><a class="btn" href="plan-a-visit.html">Plan your visit</a><a class="btn ghost" href="contact.html">Contact us</a></div></div>
</div></section>'''
    services += mapblock("Find us", tint=False)
    page("services.html", "Service times", services)

    # ---------------- WATCH ----------------
    watch = hero_banner("Watch online", "Worship with us, wherever you are", "Our English services stream live every Sunday at 9am and 11am.", "net.jpg") + f'''
<section class="block"><div class="wrap">
  <div class="player"><img src="img/vicar.jpg" alt=""><div class="pl"><a class="playbtn big" href="https://www.youtube.com/@anglicanathtcsingapore1347" target="_blank" rel="noopener" aria-label="Watch on YouTube">{icon("play")}</a><b>Watch live on YouTube</b><span>Sundays 9am and 11am</span></div></div>
</div></section>
<section class="block tint" id="past"><div class="wrap">
  <h2 class="c">Past sermons</h2><p class="sub">Catch up on recent messages. Titles and videos {TBC}</p>
  <div class="grid3">
    <a class="vcard" href="https://www.youtube.com/@anglicanathtcsingapore1347" target="_blank" rel="noopener"><div class="vthumb">{icon("play")}</div><b>Sermon title</b><span>Speaker · Date {TBC}</span></a>
    <a class="vcard" href="https://www.youtube.com/@anglicanathtcsingapore1347" target="_blank" rel="noopener"><div class="vthumb">{icon("play")}</div><b>Sermon title</b><span>Speaker · Date {TBC}</span></a>
    <a class="vcard" href="https://www.youtube.com/@anglicanathtcsingapore1347" target="_blank" rel="noopener"><div class="vthumb">{icon("play")}</div><b>Sermon title</b><span>Speaker · Date {TBC}</span></a>
  </div>
</div></section>'''
    page("watch.html", "Watch online", watch)

    # ---------------- ABOUT ----------------
    staff = ["James Chan, Pastor", "Geraldine Lau, Pastor", "Owen Lum, Brother", "朱晓芸, 传道", "林爱铨, 同工", "夏日燕, 干事", "Betty Tan, Admin", "Jeremy Yip, Facilities", "Phua Eng Ann, Verger"]
    about = hero_banner("About us", "A spiritual home for life's journey", "An Anglican church on Hamilton Road, part of the Diocese of Singapore.", "fellowship.jpg") + f'''
<section class="block"><div class="wrap split">
  <div class="roundpic tall"><img src="img/vicar.jpg" alt="Revd Adrian Chong"></div>
  <div><div class="kicker">Welcome message</div><h2>You're welcome here</h2>
  <p class="body">Welcome to Holy Trinity Church. This is the spiritual home of a group of Christ followers who will support each other throughout life's journey. A listening ear and prayer are what we can offer to be connected to you. We welcome you to join us in seeking healing, freedom, joy, and to know Christ.</p>
  <p class="body zh">欢迎来到圣三一堂。这是一群彼此扶持，同走属灵天路的基督追随者属灵的家。我们会籍着聆听和祷告与你们联系。我们欢迎你们一同来寻求医治、自由、喜乐，并认识耶稣基督。</p>
  <p class="sig">Revd Adrian Chong Kum Cheong, Acting Vicar</p></div>
</div></section>
<section class="block green"><div class="wrap center">
  <div class="kicker light">Vision and mission</div>
  <h2 class="light">To be a caring community of believers in Jesus Christ our Lord and Saviour.</h2>
  <p class="sub light">We seek to fulfil the Great Commission in the power of the Holy Spirit.</p>
</div></section>
<section class="block" id="team"><div class="wrap">
  <h2 class="c">Our team</h2><p class="sub">Led by Revd Adrian Chong, Acting Vicar.</p>
  <div class="team">{"".join(f"<div>{s}</div>" for s in staff)}</div>
</div></section>'''
    page("about.html", "About us", about, "about.html")

    # ---------------- GROUPS ----------------
    groups = hero_banner("Cell groups", "Life is better together", "Godly relationships are vital for growth in Christ. Whoever you are, there's a cell group for you.", "fellowship.jpg") + f'''
<section class="block"><div class="wrap">
  <p class="lead">In Acts 2, the early church gathered not only as a big group in the temple courts but also in their homes as smaller groups. That's why we gather on Sundays and in cell groups during the week.</p>
  <div class="grid3">
    <div class="gcard"><img src="img/building.jpg" alt=""><h3>Senior Group</h3><p>Fellowship, prayer and the Word for our golden years.</p></div>
    <div class="gcard"><img src="img/fellowship.jpg" alt=""><h3>Working Adults</h3><p>Grow in faith alongside others balancing work and family.</p></div>
    <div class="gcard"><img src="img/youngadults.jpg" alt=""><h3>Young Adults</h3><p>Friendship and faith for students and young working adults.</p></div>
  </div>
</div></section>
<section class="block tint"><div class="wrap split">
  <div><h2>Find your group</h2><p class="sub left">Tell us a little about yourself and we'll connect you with a cell group near you.</p></div>
  <form class="form" data-form><label>Your name<input required></label><label>Email or phone<input required></label><label>Group type<select><option>Senior Group</option><option>Working Adults</option><option>Young Adults</option></select></label><button class="btn" type="submit">Connect me</button><p class="thanks" hidden>Thank you! Someone from our cell ministry will be in touch.</p></form>
</div></section>'''
    page("groups.html", "Cell groups", groups, "groups.html")

    # ---------------- MINISTRIES ----------------
    mins = hero_banner("Ministries", "A place for every generation", "Find where you belong, and where you can serve.", "youth.jpg") + f'''
<section class="block" id="children"><div class="wrap split">
  <div class="roundpic"><img src="img/kids.jpg" alt=""></div>
  <div><div class="kicker">Children</div><h2>Children's Ministry</h2><p class="body">We're committed to teaching and training children in the Word of God, because Scripture is "God-breathed and is useful for teaching, rebuking, correcting and training in righteousness" (2 Timothy 3:16).</p><p class="body">Chinese Sunday School: Sundays 9am. English Sunday School: Sundays 11am.</p></div>
</div></section>
<section class="block tint" id="youth"><div class="wrap split rev">
  <div><div class="kicker">Youth</div><h2>NET Youth</h2>
  <div class="net"><div><b>N</b><span>Nurture</span><p>A shore where young people can surrender all to God and let Jesus lead, like the disciples in Luke 5:11.</p></div><div><b>E</b><span>Empower</span><p>Living a victorious life in Christ, in the power of the Holy Spirit.</p></div><div><b>T</b><span>Transform</span><p>A new identity and purpose, as fishermen became fishers of men.</p></div></div></div>
  <div class="roundpic"><img src="img/net.jpg" alt=""></div>
</div></section>
<section class="block" id="young-adults"><div class="wrap split">
  <div class="roundpic"><img src="img/youngadults.jpg" alt=""></div>
  <div><div class="kicker">Young adults</div><h2>Young Adults</h2><p class="body">Faith, friendship and real conversations for students and young working adults.</p><div class="ctas"><a class="btn" href="groups.html">Find a group</a></div></div>
</div></section>
<section class="block tint"><div class="wrap center"><h2>Want to serve?</h2><p class="sub">There are many ways to use your gifts at Holy Trinity. Ministry list {TBC}</p><a class="btn" href="contact.html">Get in touch</a></div></section>'''
    page("ministries.html", "Ministries", mins, "ministries.html")

    # ---------------- EVENTS ----------------
    events = hero_banner("Events", "What's coming up", "Join us at our upcoming gatherings and celebrations.", "youngadults.jpg") + f'''
<section class="block"><div class="wrap">
  <div class="events">
    <div class="ev"><div class="date"><b>{TBC}</b></div><div><h3>Christmas services</h3><p>Celebrate the birth of Jesus with us. Dates and times to confirm.</p></div><a class="btn ghost" href="plan-a-visit.html">Plan a visit</a></div>
    <div class="ev"><div class="date"><b>Weekly</b></div><div><h3>Cell groups</h3><p>Seniors, working adults and young adults meet during the week.</p></div><a class="btn ghost" href="groups.html">Find a group</a></div>
    <div class="ev"><div class="date"><b>Sundays</b></div><div><h3>Sunday School</h3><p>9am Chinese and 11am English, for children.</p></div><a class="btn ghost" href="ministries.html#children">Learn more</a></div>
  </div>
  <p class="note">The church team can add and update events here easily from a phone.</p>
</div></section>'''
    page("events.html", "Events", events, "events.html")

    # ---------------- GIVE ----------------
    give = '<div class="optional"><div class="wrap"><b>Optional page.</b> Holy Trinity doesn\'t have online giving today. If you\'d like it, I can add this page with your PayNow and bank details. If not, it can simply be left out.</div></div>' + hero_banner("Give", "Partner with us in God's work", "Thank you for your generosity. Every gift helps us care for our community and share the love of Christ.", "fellowship.jpg") + f'''
<section class="block"><div class="wrap grid3">
  <div class="fact">{icon("phone")}<h3>PayNow</h3><p>UEN and reference {TBC}</p></div>
  <div class="fact">{icon("mail")}<h3>Bank transfer</h3><p>Account details {TBC}</p></div>
  <div class="fact">{icon("church")}<h3>In person</h3><p>Give during our Sunday services at 1 Hamilton Road.</p></div>
</div></section>
<section class="block tint"><div class="wrap center"><p class="verse">"Each of you should give what you have decided in your heart to give, not reluctantly or under compulsion, for God loves a cheerful giver."</p><p class="sub">2 Corinthians 9:7 (NIV)</p></div></section>'''
    page("give.html", "Online giving (optional)", give)

    # ---------------- CHINESE ----------------
    zh = hero_banner("华文堂", "欢迎来到圣三一堂", "华文崇拜：每周日早上9点", "fellowship.jpg") + f'''
<section class="block"><div class="wrap split">
  <div class="roundpic"><img src="img/building.jpg" alt=""></div>
  <div><h2>欢迎你</h2><p class="body">这是一群彼此扶持，同走属灵天路的基督追随者属灵的家。我们会籍着聆听和祷告与你们联系。我们欢迎你们一同来寻求医治、自由、喜乐，并认识耶稣基督。</p>
  <p class="body">崇拜时间：每周日早上9点<br>儿童主日学：每周日早上9点（华文）<br>地址：1 Hamilton Road, Singapore 209175</p>
  <div class="ctas"><a class="btn" href="plan-a-visit.html">计划来访</a><a class="btn ghost" href="contact.html">联络我们</a></div></div>
</div></section>'''
    zh += mapblock("地图 Map", tint=True)
    page("chinese.html", "华文堂", zh)

    # ---------------- CONTACT ----------------
    contact = hero_banner("Contact", "We're here for you", "Ask a question, share your testimony, or send us a prayer request.", "youngadults.jpg") + f'''
<section class="block"><div class="wrap split">
  <div>
    <div class="facts one">
      <div class="fact">{icon("phone")}<h3>Call us</h3><p>6296 5336<br>Mon to Fri, 8:30am to 5pm</p></div>
      <div class="fact">{icon("mail")}<h3>Email</h3><p>admin@holytrinitychurch.org.sg</p></div>
      <div class="fact">{icon("pin")}<h3>Visit</h3><p>1 Hamilton Road, Singapore 209175</p></div>
    </div>
  </div>
  <form class="form" data-form><label>Type of request<select><option>Question for us</option><option>Testimony to share</option><option>Prayer request</option></select></label><label>Your name<input required></label><label>Email or phone<input required></label><label>Message<textarea rows="5" required></textarea></label><button class="btn" type="submit">Send</button><p class="thanks" hidden>Thank you! Your request has been received.</p></form>
</div></section>'''
    contact += mapblock("Find us", tint=True)
    page("contact.html", "Contact", contact)
    finish_site(OUT, HTC_CFG, page)


CSS = r"""
:root{--green:#1e3f23;--green2:#2b4731;--leaf:#22752f;--mist:#eef2ee;--ink:#1a1b1f;--mute:#5d6c64;--line:#e3e8e3;--paper:#fff;--font:"DM Sans",-apple-system,"Segoe UI",Roboto,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:var(--font);color:var(--ink);background:var(--paper);font-size:16px;line-height:1.6}
a{color:inherit;text-decoration:none}
img{display:block;max-width:100%}
button{font:inherit;cursor:pointer;background:none;border:0;color:inherit}
.i{width:20px;height:20px;flex:none}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}
.concept{background:#f6f6f6;color:#777;font-size:11.5px;text-align:center;padding:5px 12px}
.tbc{display:inline-block;font-size:11px;font-weight:700;background:#ffe9a8;color:#6b4e00;padding:1px 7px;border-radius:4px;vertical-align:middle}
.btn{display:inline-flex;align-items:center;gap:6px;white-space:nowrap;background:var(--green);color:#fff;border-radius:999px;padding:12px 22px;font-weight:700;font-size:15px;border:0}
.btn .i{width:16px;height:16px}
.btn.sm{padding:9px 18px;font-size:14px}
.btn.ghost{background:transparent;color:var(--green);box-shadow:inset 0 0 0 1.5px var(--green)}
.btn.white{background:#fff;color:var(--ink)}
.btn.glass{background:rgba(255,255,255,.18);color:#fff;backdrop-filter:blur(6px)}
.btn.wide{width:100%;justify-content:center;margin:8px 0 18px}
.mini{background:var(--green);color:#fff;border-radius:999px;padding:5px 14px;font-weight:700;font-size:13px;white-space:nowrap}

.announce{background:linear-gradient(90deg,#d9ead3,#a9d18e);color:var(--green)}
.announce .wrap{display:flex;justify-content:space-between;align-items:center;gap:12px;padding-top:9px;padding-bottom:9px;font-size:14px}

.top{position:sticky;top:0;z-index:40;background:#fff;border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;gap:20px;height:68px}
.left{display:flex;align-items:center;gap:14px}
.iconbtn{width:40px;height:40px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center}
.iconbtn:hover{background:var(--mist)}
.logo img{height:38px;width:auto}
.live{display:inline-flex;align-items:center;gap:6px;background:#d93025;color:#fff;font-size:11px;font-weight:700;letter-spacing:.06em;padding:4px 10px;border-radius:999px}
.live i{width:7px;height:7px;border-radius:50%;background:#fff;animation:pulse 1.6s infinite}
@keyframes pulse{50%{opacity:.3}}
.search{flex:1;max-width:340px;margin:0 auto;display:flex;align-items:center;gap:10px;border:1px solid var(--line);border-radius:999px;padding:8px 16px;color:var(--mute);font-size:14px}
.right{display:flex;align-items:center;gap:22px;font-size:14.5px;font-weight:500}
.right a.on{color:var(--leaf)}
.only-m{display:none}

.overlay{position:fixed;inset:0;z-index:60;background:rgba(10,20,12,.45)}
.drawer{position:absolute;left:0;top:0;bottom:0;width:min(380px,88vw);background:#fff;padding:20px 22px;overflow:auto;animation:slide .25s ease}
@keyframes slide{from{transform:translateX(-30px);opacity:0}}
.dhead{display:flex;justify-content:space-between;align-items:center}
.dhead img{height:40px}
.dgroup{border-top:1px solid var(--line);padding:14px 0}
.dlabel{font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--leaf);margin-bottom:4px}
.dgroup a{display:flex;justify-content:space-between;align-items:center;padding:9px 0;font-weight:500;font-size:17px}
.dgroup a .i{width:16px;color:var(--mute)}
.dfoot{font-size:13px;color:var(--mute);border-top:1px solid var(--line);padding-top:14px}
.searchbox{max-width:620px;margin:90px auto 0;background:#fff;border-radius:18px;padding:16px;box-shadow:0 20px 60px rgba(0,0,0,.2)}
.sfield{display:flex;align-items:center;gap:10px;border-bottom:1px solid var(--line);padding:4px 4px 12px}
.sfield input{flex:1;border:0;font:inherit;font-size:18px;outline:none}
.results a{display:flex;justify-content:space-between;padding:12px 6px;border-bottom:1px solid var(--line)}
.results a:hover{background:var(--mist)}
.results small{color:var(--mute)}

.carousel{position:relative;height:min(76vh,620px);background:var(--green);overflow:hidden}
.slide{position:absolute;inset:0;opacity:0;transition:opacity .6s}
.slide.on{opacity:1;z-index:1}
.slide img{width:100%;height:100%;object-fit:cover}
.slide:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.05) 40%,rgba(0,0,0,.65))}
.cap{position:absolute;left:0;right:0;bottom:0;z-index:2;color:#fff;max-width:1180px;margin:0 auto;padding:0 24px 44px;display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap}
.cap h1{font-size:34px;line-height:1.1;font-weight:700;letter-spacing:-.02em}
.cap p{opacity:.92;margin-top:6px;max-width:520px}
.ctas{display:flex;gap:10px;flex-wrap:wrap;margin-top:20px}
.cap .ctas{margin-top:0}
.arrow{position:absolute;top:50%;transform:translateY(-50%);z-index:3;width:44px;height:44px;border-radius:50%;background:rgba(255,255,255,.9);display:flex;align-items:center;justify-content:center;color:var(--ink)}
.arrow.prev{left:18px}.arrow.next{right:18px}
.arrow.small{position:static;transform:none;background:#fff;border:1px solid var(--line);width:40px;height:40px}
.dots{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);z-index:3;display:flex;gap:8px}
.dot{width:8px;height:8px;border-radius:50%;background:rgba(255,255,255,.5)}
.dot.on{background:#fff;width:22px;border-radius:6px}

.block{padding:84px 0}
.block.tint{background:var(--mist)}
.block.green{background:var(--green);color:#fff}
.center{text-align:center}
h2{font-size:34px;line-height:1.15;font-weight:700;letter-spacing:-.02em;color:var(--green)}
h2.c{text-align:center}
h2.light{color:#fff;max-width:820px;margin:10px auto 0}
.sub{color:var(--mute);max-width:620px;margin:10px auto 0;text-align:center}
.sub.left{text-align:left;margin-left:0}
.sub.light{color:rgba(255,255,255,.8)}
.kicker{font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--leaf)}
.kicker.light{color:#bfe0b4}
.lead{font-size:19px;color:#3b453f;max-width:760px;margin-bottom:36px}
.body{font-size:17px;color:#3b453f;margin-top:14px}
.zh{color:var(--mute)}
.sig{margin-top:18px;font-weight:700;color:var(--green)}
.note{margin-top:24px;color:var(--mute);font-size:14px;text-align:center}

.exps{display:grid;grid-template-columns:repeat(4,1fr);margin-top:44px;text-align:left}
.exp{padding:6px 24px;border-left:1px solid var(--line)}
.exp:first-child{border-left:0}
.exp .i{width:26px;height:26px;color:var(--green)}
.exp h3{font-size:17px;margin-top:14px}
.exp p{color:var(--mute);font-size:14.5px;margin-top:6px;min-height:68px}
.exp a{display:inline-flex;align-items:center;gap:4px;font-weight:700;font-size:14px;margin-top:10px}
.exp a .i{width:14px;height:14px}

.sermon{display:grid;grid-template-columns:1.1fr .9fr;gap:48px;align-items:center}
.thumb{position:relative;border-radius:18px;overflow:hidden;aspect-ratio:16/10;background:var(--green)}
.thumb img{width:100%;height:100%;object-fit:cover;opacity:.85}
.playbtn{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:72px;height:72px;border-radius:50%;background:#fff;color:var(--green);display:flex;align-items:center;justify-content:center}
.playbtn .i{width:28px;height:28px;fill:currentColor}

.rowhead{display:flex;justify-content:space-between;align-items:flex-end;gap:20px}
.scrollbtns{display:flex;gap:8px}
.hscroll{display:grid;grid-auto-flow:column;grid-auto-columns:calc((100% - 60px)/4);gap:20px;overflow-x:auto;scroll-snap-type:x mandatory;margin-top:32px;padding-bottom:8px;scrollbar-width:none}
.hscroll::-webkit-scrollbar{display:none}
.ccard{scroll-snap-align:start}
.ccard .pic{border-radius:16px;overflow:hidden;aspect-ratio:4/5}
.ccard img{width:100%;height:100%;object-fit:cover;transition:transform .4s}
.ccard:hover img{transform:scale(1.04)}
.ccard b{display:block;margin-top:12px;font-size:17px}
.ccard span{display:inline-flex;align-items:center;gap:4px;color:var(--mute);font-size:14px}
.ccard span .i{width:14px}

.two{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:36px}
.big{position:relative;border-radius:20px;overflow:hidden;aspect-ratio:16/10;color:#fff}
.big img{width:100%;height:100%;object-fit:cover}
.big:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 45%,rgba(0,0,0,.7))}
.big div{position:absolute;left:22px;bottom:20px;z-index:2}
.big b{display:block;font-size:24px}

.cta{background:var(--green);color:#fff;text-align:center;padding:84px 0}
.cta h2{color:#fff}
.cta p{opacity:.8;margin:10px 0 24px}

.pagehero{position:relative;height:380px;color:#fff;display:flex;align-items:flex-end;background:var(--green);overflow:hidden}
.pagehero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.pagehero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,35,18,.25),rgba(15,35,18,.8))}
.pagehero .wrap{position:relative;z-index:2;width:100%;padding-bottom:44px}
.pagehero .kicker{color:#cfe8c5}
.pagehero h1{font-size:44px;line-height:1.08;letter-spacing:-.02em;margin-top:6px;max-width:760px}
.pagehero p{opacity:.9;max-width:620px;margin-top:10px;font-size:17px}

.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.facts.one{grid-template-columns:1fr}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:32px}
.fact{border:1px solid var(--line);border-radius:16px;padding:24px;background:#fff}
.fact .i{width:26px;height:26px;color:var(--green)}
.fact h3{margin-top:12px;font-size:17px}
.fact p{color:var(--mute);margin-top:4px}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;margin-top:36px}
.steps div{background:#fff;border-radius:16px;padding:24px}
.steps span{display:inline-flex;width:32px;height:32px;border-radius:50%;background:var(--green);color:#fff;align-items:center;justify-content:center;font-weight:700}
.steps h3{margin-top:14px;font-size:17px}
.steps p{color:var(--mute);font-size:15px;margin-top:6px}

.split{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.roundpic{border-radius:20px;overflow:hidden;aspect-ratio:4/3;background:var(--mist)}
.roundpic.tall{aspect-ratio:4/5;max-width:420px}
.roundpic img{width:100%;height:100%;object-fit:cover}
.form{display:grid;gap:14px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:26px}
.form label{display:grid;gap:6px;font-weight:500;font-size:14px}
.form input,.form select,.form textarea{font:inherit;font-size:16px;border:1px solid var(--line);border-radius:10px;padding:11px 12px;background:#fff}
.form .btn{justify-self:start}
.thanks{color:var(--leaf);font-weight:700}

.svc{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.scard{border:1px solid var(--line);border-radius:18px;padding:28px}
.scard .time{font-size:36px;font-weight:700;color:var(--green);letter-spacing:-.02em}
.scard h3{font-size:19px;margin-top:4px}
.scard p{color:var(--mute);margin-top:6px}
.scard a{display:inline-flex;align-items:center;gap:4px;font-weight:700;margin-top:14px;font-size:14px}
.scard a .i{width:14px}

.player{position:relative;border-radius:20px;overflow:hidden;aspect-ratio:16/8;background:#0f2312}
.player img{width:100%;height:100%;object-fit:cover;opacity:.45}
.pl{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;color:#fff;text-align:center}
.pl .playbtn{position:static;transform:none;margin-bottom:8px}
.pl b{font-size:22px}
.vcard .vthumb{aspect-ratio:16/9;border-radius:14px;background:var(--green2);color:#fff;display:flex;align-items:center;justify-content:center}
.vcard .vthumb .i{width:34px;height:34px;fill:currentColor}
.vcard b{display:block;margin-top:10px}
.vcard span{color:var(--mute);font-size:14px}

.team{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:28px}
.team div{border:1px solid var(--line);border-radius:12px;padding:14px 16px;font-weight:500}
.gcard img{border-radius:16px;aspect-ratio:4/3;object-fit:cover;width:100%}
.gcard h3{margin-top:12px}
.gcard p{color:var(--mute);font-size:15px}
.net{display:grid;gap:14px;margin-top:18px}
.net div{display:grid;grid-template-columns:44px 1fr;column-gap:14px}
.net b{grid-row:span 2;width:44px;height:44px;border-radius:12px;background:var(--green);color:#fff;display:flex;align-items:center;justify-content:center;font-size:20px}
.net span{font-weight:700}
.net p{color:var(--mute);font-size:15px}
.split.rev{grid-template-columns:1fr 1fr}
.events{display:grid;gap:14px}
.ev{display:grid;grid-template-columns:140px 1fr auto;gap:20px;align-items:center;border:1px solid var(--line);border-radius:16px;padding:20px 24px}
.ev .date b{font-size:20px;color:var(--green)}
.ev p{color:var(--mute)}
.verse{font-size:26px;line-height:1.4;font-weight:500;color:var(--green);max-width:780px;margin:0 auto}

.map{margin-top:28px;border-radius:20px;overflow:hidden;border:1px solid var(--line);aspect-ratio:16/7;background:var(--mist)}
.map iframe{width:100%;height:100%;border:0;display:block}
.optional{background:#fff4d6;color:#5a4300;border-bottom:1px solid #f0dfaa;font-size:14.5px}
.optional .wrap{padding-top:12px;padding-bottom:12px}
.foot{background:#13261a;color:rgba(255,255,255,.75);padding:56px 0 28px;font-size:14.5px}
.fgrid{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:28px}
.flogo{height:44px;background:#fff;border-radius:8px;padding:4px 8px;margin-bottom:12px}
.foot b{display:block;color:#fff;margin-bottom:8px}
.foot a{display:block;padding:3px 0}
.soc a{display:inline;padding:0;text-decoration:underline;text-underline-offset:3px}
.foot a:hover{color:#fff}
.fbottom{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;border-top:1px solid rgba(255,255,255,.12);margin-top:36px;padding-top:20px}

@media(max-width:960px){
  .right,.search{display:none}
  .only-m{display:inline-flex;margin-left:auto}
  .exps{grid-template-columns:1fr 1fr;gap:28px 0}
  .exp:nth-child(3){border-left:0}
  .sermon,.split,.split.rev,.two{grid-template-columns:1fr;gap:28px}
  .hscroll{grid-auto-columns:70%}
  .facts,.steps,.grid3,.svc,.team{grid-template-columns:1fr 1fr}
  .fgrid{grid-template-columns:1fr 1fr}
  .ev{grid-template-columns:1fr;gap:6px}
}
@media(max-width:600px){
  .wrap{padding:0 18px}
  .announce .wrap{font-size:13px}
  .carousel{height:540px}
  .cap h1{font-size:28px}
  .arrow.prev,.arrow.next{display:none}
  .exps,.facts,.steps,.grid3,.svc,.team{grid-template-columns:1fr}
  .exp{border-left:0;padding:0}
  .exp p{min-height:0}
  .block{padding:60px 0}
  h2{font-size:28px}
  .pagehero{height:320px}.pagehero h1{font-size:32px}
  .rowhead .scrollbtns{display:none}
  .map{aspect-ratio:4/5}
  .rowhead{flex-direction:column;align-items:flex-start}
  .hscroll{grid-auto-columns:78%}
}
"""

JS = r"""
// Drawer and search overlays
document.querySelectorAll('[data-open]').forEach(b=>b.addEventListener('click',()=>{
  const el=document.getElementById(b.dataset.open); el.hidden=false; document.body.style.overflow='hidden';
  if(b.dataset.open==='search'){const q=document.getElementById('q'); q.value=''; render(''); setTimeout(()=>q.focus(),50);}
}));
document.querySelectorAll('.overlay').forEach(o=>o.addEventListener('click',e=>{
  if(e.target===o||e.target.closest('[data-close]')){o.hidden=true;document.body.style.overflow='';}
}));
document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('.overlay').forEach(o=>{o.hidden=true;document.body.style.overflow='';});});

// Simple site search
const PAGES=[
 ['Plan a visit','plan-a-visit.html','first time new parking kids childcare directions mrt'],
 ['Service times','services.html','sunday 9am 11am english chinese worship'],
 ['Watch online','watch.html','live stream sermon video youtube'],
 ['华文堂 Chinese Congregation','chinese.html','chinese mandarin 华文 崇拜'],
 ['Cell groups','groups.html','cell group seniors working adults young adults community'],
 ['Ministries','ministries.html','children sunday school net youth young adults serve'],
 ['Events','events.html','christmas events calendar'],
 ['About us','about.html','story vision mission vicar team staff anglican'],
 ['Online giving (optional)','give.html','give tithe offering paynow donate'],
 ['Contact us','contact.html','contact phone email prayer request testimony question'],
];
function render(q){
  const r=document.getElementById('results'); if(!r)return; q=q.trim().toLowerCase();
  const list=PAGES.filter(p=>!q||(p[0]+' '+p[2]).toLowerCase().includes(q));
  r.innerHTML=list.length?list.map(p=>`<a href="${p[1]}"><span>${p[0]}</span><small>${p[1].replace('.html','')}</small></a>`).join(''):'<p style="padding:14px;color:#5d6c64">No results. Try "visit", "youth" or "give".</p>';
}
const qi=document.getElementById('q'); if(qi) qi.addEventListener('input',e=>render(e.target.value));

// Hero carousel
const car=document.querySelector('[data-carousel]');
if(car){
  const slides=[...car.querySelectorAll('.slide')], dots=[...car.querySelectorAll('.dot')]; let i=0, t;
  const go=n=>{slides[i].classList.remove('on');dots[i].classList.remove('on');i=(n+slides.length)%slides.length;slides[i].classList.add('on');dots[i].classList.add('on');};
  const auto=()=>{clearInterval(t);t=setInterval(()=>go(i+1),6000);};
  car.querySelector('.next').addEventListener('click',()=>{go(i+1);auto();});
  car.querySelector('.prev').addEventListener('click',()=>{go(i-1);auto();});
  dots.forEach((d,n)=>d.addEventListener('click',()=>{go(n);auto();}));
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches) auto();
}

// Horizontal cards
document.querySelectorAll('[data-scroll]').forEach(b=>b.addEventListener('click',()=>{
  const h=document.getElementById('hscroll'); h.scrollBy({left:h.clientWidth*0.8*Number(b.dataset.scroll),behavior:'smooth'});
}));

// Forms (concept only: show a thank-you message)
document.querySelectorAll('[data-form]').forEach(f=>f.addEventListener('submit',e=>{
  e.preventDefault(); f.querySelector('.thanks').hidden=false; f.querySelector('button[type=submit]').disabled=true;
}));
"""



# ======================================================================
# Front-End Checklist pass (frontendchecklist.io): SEO, accessibility and
# performance fixes applied to every generated page, shared with build_cor_site.
# ======================================================================
import re as _re
import subprocess as _sp

HTC_CFG = {
    "base": "https://www.holytrinitychurch.org.sg/",
    "site": "Holy Trinity Church",
    "logo_crop": "379x379+0+0",
    "desc": {
        "index.html": "Holy Trinity Church is an Anglican church at 1 Hamilton Road, Singapore. Join us on Sundays at 9am and 11am (English) and 9am (Chinese).",
        "plan-a-visit.html": "Planning your first visit to Holy Trinity Church? Service times, directions from Lavender and Bendemeer MRT, parking and Sunday School.",
        "services.html": "Sunday service times at Holy Trinity Church, Hamilton Road: English at 9am and 11am, Chinese at 9am, with Sunday School for children.",
        "watch.html": "Watch Holy Trinity Church's English services live every Sunday at 9am and 11am, and catch up on past sermons.",
        "about.html": "About Holy Trinity Church: our vision, a welcome from our Acting Vicar Revd Adrian Chong, and our staff team.",
        "groups.html": "Find a cell group at Holy Trinity Church, for seniors, working adults and young adults.",
        "ministries.html": "Children's Ministry, NET Youth and Young Adults at Holy Trinity Church, Singapore.",
        "events.html": "Upcoming events at Holy Trinity Church, Hamilton Road, Singapore.",
        "give.html": "Ways to give to Holy Trinity Church.",
        "chinese.html": "圣三一堂华文崇拜：每周日早上9点，1 Hamilton Road, Singapore 209175。",
        "contact.html": "Contact Holy Trinity Church: call 6296 5336, email the church office, or send a question, testimony or prayer request.",
        "404.html": "Page not found.",
    },
    "jsonld": {
        "@context": "https://schema.org", "@type": "Church", "name": "Holy Trinity Church",
        "url": "https://www.holytrinitychurch.org.sg/", "telephone": "+65 6296 5336",
        "address": {"@type": "PostalAddress", "streetAddress": "1 Hamilton Road", "postalCode": "209175", "addressCountry": "SG"},
        "sameAs": ["https://www.instagram.com/holytrinitychurch.sg/", "https://www.facebook.com/holytrinitychurch.org.sg/", "https://www.youtube.com/@anglicanathtcsingapore1347"],
    },
}

CHECKLIST_CSS = r"""
.skip{position:absolute;left:12px;top:-60px;z-index:100;background:var(--ink);color:#fff;padding:10px 16px;border-radius:8px;font-weight:700}
.skip:focus{top:12px}
:focus-visible{outline:3px solid #f2b705;outline-offset:3px;border-radius:6px}
.concept{color:#4a4a4a}
.right a{padding:12px 2px}
.dot{width:24px;height:24px;background:none;display:flex;align-items:center;justify-content:center}
.dot:before{content:"";width:8px;height:8px;border-radius:50%;background:rgba(255,255,255,.55)}
.dot.on{width:34px;background:none}
.dot.on:before{width:22px;border-radius:6px;background:#fff}
.dots{gap:2px}
.cap h2{font-size:34px;line-height:1.1;font-weight:700;letter-spacing:-.02em;color:#fff}
h2.h3{font-size:17px;letter-spacing:0;color:inherit;margin-top:12px}
.scard h2.h3,.gcard h2.h3{font-size:19px}
.ev h2.h3{font-size:18px;margin-top:0}
.slide[inert]{visibility:hidden}
@media(max-width:600px){.cap h2{font-size:28px}}
.foot a{padding:6px 0}
.exp a,.scard a,.ccard span,.soc a{padding:4px 0;display:inline-flex;min-height:24px;align-items:center}
.fbottom a,.fbottom span{min-height:24px;display:inline-flex;align-items:center}
.fbottom .soc{gap:10px}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
"""

CHECKLIST_JS = r"""
// keep hidden carousel slides out of keyboard and screen reader focus
document.querySelectorAll('[data-carousel]').forEach(c=>{
  const sync=()=>c.querySelectorAll('.slide').forEach(s=>{ if(s.classList.contains('on')) s.removeAttribute('inert'); else s.setAttribute('inert',''); });
  new MutationObserver(sync).observe(c,{subtree:true,attributes:true,attributeFilter:['class']}); sync();
});
"""


def finalize(html, fname, cfg):
    """Apply checklist fixes to one generated page."""
    desc = cfg["desc"].get(fname, cfg["desc"]["index.html"])
    url = cfg["base"] + ("" if fname == "index.html" else fname)
    title = _re.search(r"<title>(.*?)</title>", html).group(1)
    head = (f'<meta name="description" content="{desc}">\n<link rel="canonical" href="{url}">\n'
            f'<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">'
            f'<meta property="og:url" content="{url}"><meta property="og:image" content="{cfg["base"]}img/og.jpg"><meta name="twitter:card" content="summary_large_image">\n'
            '<link rel="icon" type="image/png" sizes="192x192" href="favicon.png"><link rel="apple-touch-icon" href="favicon.png">\n'
            '<meta name="theme-color" content="#ffffff">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n')
    if fname == "index.html":
        import json as _json
        head += f'<script type="application/ld+json">{_json.dumps(cfg["jsonld"], ensure_ascii=False)}</script>\n'
    html = html.replace("</title>", "</title>\n" + head, 1)
    # skip link, landmark for notices, main target
    html = html.replace("<body>", '<body>\n<a class="skip" href="#main">Skip to content</a>\n<div role="region" aria-label="Site notice">', 1)
    html = html.replace('<header class="top">', '</div>\n<header class="top">', 1)
    html = html.replace("<main>", '<main id="main" tabindex="-1">', 1)
    html = html.replace('<input id="q" type="search"', '<input id="q" type="search" aria-label="Search the site"', 1)
    # carousel: one H1, hidden slides inert
    n = 0
    def _slide(m):
        nonlocal n
        n += 1
        tag = "h1" if n == 1 else "h2"
        return m.group(1) + ("" if n == 1 else " inert") + m.group(2) + f"<{tag}>" + m.group(3) + f"</{tag}>"
    html = _re.sub(r'(<div class="slide(?: on)?")(><img [^>]*><div class="cap"><div>)<h1>(.*?)</h1>', _slide, html)
    # heading order: card titles that come before any H2 become H2s styled as H3s
    main = html[html.find('<main'):html.find('</main>')]
    first_h2, first_h3 = main.find('<h2'), main.find('<h3')
    if first_h3 != -1 and (first_h2 == -1 or first_h3 < first_h2):
        cut = first_h2 if first_h2 != -1 else len(main)
        fixed = _re.sub(r"<h3>(.*?)</h3>", r'<h2 class="h3">\1</h2>', main[:cut]) + main[cut:]
        html = html.replace(main, fixed, 1)
    # images: lazy-load everything except the first slide, page banners and logos
    def _img(m):
        tag = m.group(0)
        if "loading=" in tag:
            return tag
        eager = 'class="bg"' in tag or "logo" in tag
        return tag.replace("<img ", '<img fetchpriority="high" ' if eager else '<img ', 1)
    html = _re.sub(r'<section class="pagehero"><img ', '<section class="pagehero"><img class="bg" ', html)
    html = _re.sub(r'(<div class="slide on"><img )', r'\1class="bg" ', html)
    html = _re.sub(r"<img [^>]*>", _img, html)
    html = html.replace('<script src="app.js"></script>', '<script src="app.js" defer></script>')
    html = html.replace(' target="_blank" rel="noopener"', ' rel="noopener"')
    return html


def finish_site(out, cfg, page_fn):
    """Site-level checklist items: 404 page, robots.txt, sitemap, favicon, WebP images."""
    page_fn("404.html", "Page not found", '<section class="block center" style="padding:120px 0"><div class="wrap"><h1 style="font-size:44px;color:var(--green)">Page not found</h1><p class="sub">Sorry, we couldn\'t find that page. It may have moved.</p><div class="ctas" style="justify-content:center"><a class="btn" href="index.html">Go to the homepage</a><a class="btn ghost" href="plan-a-visit.html">Plan a visit</a></div></div></section>')
    pages = sorted(p.name for p in out.glob("*.html") if p.name != "404.html")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {cfg['base']}sitemap.xml\n")
    urls = "".join(f"  <url><loc>{cfg['base']}{'' if p == 'index.html' else p}</loc></url>\n" for p in pages)
    (out / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    logo = out / "img" / "logo.png"
    _sp.run(["convert", str(logo), "-crop", cfg["logo_crop"], "+repage", "-resize", "192x192", "-background", "white", "-gravity", "center", "-extent", "192x192", str(out / "favicon.png")], check=True)
    # WebP: smaller images, same look
    for jpg in list((out / "img").glob("*.jpg")):
        webp = jpg.with_suffix(".opt.jpg")
        _sp.run(["convert", str(jpg), "-resize", "1400x1400>", "-quality", "72", "-interlace", "Plane", "-sampling-factor", "4:2:0", "-strip", str(webp)], check=True)
        if jpg.stem == ("hero" if (out / "img" / "hero.jpg").exists() else "youngadults"):
            _sp.run(["convert", str(jpg), "-resize", "1200x630^", "-gravity", "center", "-extent", "1200x630", "-quality", "80", str(out / "img" / "og.jpg")], check=True)
        else:
            jpg.unlink()
    for p in out.glob("*.html"):
        s = p.read_text()
        s = _re.sub(r'img/([\w-]+)\.jpg', lambda m: f"img/{m.group(1)}.opt.jpg" if m.group(1) != "og" else m.group(0), s)
        p.write_text(s)
    if (out / "img" / "hero.jpg").exists() and not (out / "img" / "og.jpg").exists():
        pass
    for leftover in (out / "img").glob("*.jpg"):
        if leftover.name != "og.jpg" and not leftover.name.endswith(".opt.jpg"):
            leftover.unlink()


if __name__ == "__main__":
    build()
    print("built", sorted(p.name for p in OUT.glob("*.html")))
