"""Build a multi-page, Elevation-style concept website for Elim Church Assembly of God.

Reuses the layout, icons, scripts and Front-End Checklist fixes from build_htc_site.py,
restyled in Elim's own brand: their logo, deep brown, rose and cream, Marcellus
headings and Nunito text. Facts and photos come from elimchurch.org.sg (checked
22 Dec 2026). Output: mockups/elim-church-full/

Run: python3 build_elim_site.py
"""
from pathlib import Path
import shutil
import subprocess
import build_htc_site as base
from build_htc_site import icon

HERE = Path(__file__).parent
OUT = HERE / "mockups" / "elim-church-full"
SRC = HERE / "sources" / "elim"
TBC = base.TBC

ADDR = "1079 Serangoon Road, Singapore 328182"
MAPQ = "Elim+Church+Assembly+of+God+1079+Serangoon+Road+Singapore+328182"
MAP_EMBED = f"https://maps.google.com/maps?q={MAPQ}&z=16&output=embed"
MAP_LINK = f"https://www.google.com/maps/search/?api=1&query={MAPQ}"
DIR_LINK = f"https://www.google.com/maps/dir/?api=1&destination={MAPQ}"
YOUTUBE = "https://www.youtube.com/@elimchurchsg"
SOC = [("Instagram", "https://www.instagram.com/elimchurchsg/"), ("Facebook", "https://www.facebook.com/elimchurchsg/"), ("YouTube", YOUTUBE)]
WHATSAPP = "https://wa.me/6562982664"
TIMES = "Sundays 9am &amp; 11am"

NAV_TOP = [("services.html", "Services"), ("ministries.html", "Ministries"), ("watch.html", "Sermons"), ("give.html", "Give"), ("about.html", "About")]
DRAWER = [
    ("Get started", [("plan-a-visit.html", "Plan a visit"), ("services.html", "Service times"), ("watch.html", "Sermons"), ("congregations.html", "Mandarin, Teochew and Myanmar")]),
    ("Grow", [("ministries.html#care-cells", "Care Cells"), ("ministries.html#ekids", "Ekids"), ("ministries.html#radi8", "Radi8 Youth"), ("events.html", "Weekly gatherings")]),
    ("About", [("about.html", "Who we are"), ("history.html", "Our history since 1928"), ("about.html#team", "Our leadership"), ("give.html", "Give"), ("contact.html", "Contact us")]),
]

ELIM_CFG = {
    "base": "https://elimchurch.org.sg/",
    "site": "Elim Church",
    "logo_crop": "500x350+0+0",
    "desc": {
        "index.html": "Elim Church is Singapore's oldest Assemblies of God church, at 1079 Serangoon Road since 1937. Join us on Sundays at 9am and 11am.",
        "plan-a-visit.html": "Planning your first visit to Elim Church? Service times, Ekids, directions from Boon Keng MRT, buses and on-site parking.",
        "services.html": "Service times at Elim Church: English Sundays 9am and 11am, Mandarin and Myanmar Sundays 11am, Teochew Saturdays 11am.",
        "congregations.html": "Elim Church's Mandarin, Teochew and Myanmar congregations, Serangoon Road, Singapore.",
        "watch.html": "Recent sermons from Elim Church Assembly of God, Singapore.",
        "about.html": "Who we are at Elim Church: our vision, core values and leadership team.",
        "history.html": "Elim Church's history since 1928, the first Assemblies of God church in Singapore.",
        "ministries.html": "Ministries at Elim Church: Care Cells, Ekids, Radi8 Youth, Family Life, Hospitality and E-Café, Worship and Missions.",
        "events.html": "Weekly gatherings at Elim Church: Miracle Moments prayer meeting, Care Cells, Radi8 and E-Café.",
        "give.html": "Give to Elim Church by PayNow, bank transfer or cheque.",
        "contact.html": "Contact Elim Church: call 6298 2204, WhatsApp 6298 2664, or send us a message.",
        "404.html": "Page not found.",
    },
    "jsonld": {
        "@context": "https://schema.org", "@type": "Church", "name": "Elim Church Assembly of God",
        "url": "https://elimchurch.org.sg/", "telephone": "+65 6298 2204", "foundingDate": "1928",
        "address": {"@type": "PostalAddress", "streetAddress": "1079 Serangoon Road", "postalCode": "328182", "addressCountry": "SG"},
        "sameAs": [u for _, u in SOC],
    },
}


def soc_html():
    return '<span class="soc">' + " · ".join(f'<a href="{u}" rel="noopener">{n}</a>' for n, u in SOC) + "</span>"


def page(fname, title, body, active=""):
    top = "".join(f'<a href="{h}" class="{"on" if h == active else ""}">{t}</a>' for h, t in NAV_TOP)
    drawer = "".join(
        f'<div class="dgroup"><div class="dlabel">{g}</div>' + "".join(f'<a href="{h}">{t}{icon("chev")}</a>' for h, t in items) + "</div>"
        for g, items in DRAWER
    )
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Elim Church (concept)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Nunito:wght@400;600;700;800&display=swap">
<link rel="stylesheet" href="style.css"></head>
<body>
<div class="concept">Concept website prepared for Elim Church Assembly of God. Not the official website. Photos and logo are from the church's current site.</div>
<div class="announce"><div class="wrap"><span><b>New here?</b> Join us this Sunday, 9am or 11am.</span><a class="mini" href="plan-a-visit.html">Plan a visit</a></div></div>
<header class="top"><div class="wrap">
  <div class="left">
    <button class="iconbtn" data-open="drawer" aria-label="Open menu">{icon("menu")}</button>
    <a class="logo" href="index.html"><img src="img/logo.png" alt="Elim Church Assembly of God"></a>
    <a class="live" href="watch.html"><i></i>LIVE</a>
  </div>
  <button class="search" data-open="search">{icon("search")}<span>Search</span></button>
  <nav class="right">{top}<a class="btn sm" href="plan-a-visit.html">Plan a visit</a></nav>
  <button class="iconbtn only-m" data-open="search" aria-label="Search">{icon("search")}</button>
</div></header>

<div class="overlay" id="drawer" hidden>
  <aside class="drawer">
    <div class="dhead"><img src="img/logo.png" alt="Elim Church"><button class="iconbtn" data-close aria-label="Close menu">{icon("close")}</button></div>
    <a class="btn wide" href="plan-a-visit.html">Plan a visit</a>
    {drawer}
    <div class="dfoot">English: {TIMES}<br>{ADDR}</div>
  </aside>
</div>

<div class="overlay" id="search" hidden>
  <div class="searchbox">
    <div class="sfield">{icon("search")}<input id="q" type="search" placeholder="Search Elim Church" autocomplete="off"><button class="iconbtn" data-close aria-label="Close search">{icon("close")}</button></div>
    <div id="results" class="results"></div>
  </div>
</div>

<main>{body}</main>

<footer class="foot"><div class="wrap">
  <div class="fgrid">
    <div><img class="flogo" src="img/logo-white.png" alt="Elim Church"><p>A Spirit-filled people and a Spirit-filled church, reaching and impacting the spiritually unresolved, here and beyond.</p></div>
    <div><b>Visit</b><a href="plan-a-visit.html">Plan a visit</a><a href="services.html">Service times</a><a href="contact.html">Contact us</a></div>
    <div><b>Grow</b><a href="ministries.html">Ministries</a><a href="events.html">Weekly gatherings</a><a href="congregations.html">Other congregations</a></div>
    <div><b>Elim</b><a href="watch.html">Sermons</a><a href="history.html">Our history</a><a href="give.html">Give</a></div>
  </div>
  <div class="fbottom"><a href="{MAP_LINK}" rel="noopener">{ADDR}</a><span>6298 2204</span>{soc_html()}</div>
</div></footer>
<script src="app.js"></script>
</body></html>"""
    (OUT / fname).write_text(base.finalize(html, fname, ELIM_CFG))


def hero(kicker, title, sub, img):
    return f'<section class="pagehero"><img src="img/{img}" alt=""><div class="wrap"><div class="kicker">{kicker}</div><h1>{title}</h1><p>{sub}</p></div></section>'


def mapblock(title="Find us", tint=False):
    return f'''<section class="block{' tint' if tint else ''}"><div class="wrap">
  <div class="rowhead"><div><h2>{title}</h2><p class="sub left">{ADDR} · Boon Keng MRT, Exit A</p></div><div class="ctas" style="margin-top:0"><a class="btn" href="{DIR_LINK}" rel="noopener">Get directions</a><a class="btn ghost" href="{MAP_LINK}" rel="noopener">Open in Google Maps</a></div></div>
  <div class="map"><iframe title="Map to Elim Church" src="{MAP_EMBED}" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
</div></section>'''


def form(fields, button, thanks):
    return f'<form class="form" data-form>{fields}<button class="btn" type="submit">{button}</button><p class="thanks" hidden>{thanks}</p></form>'


SERMONS = [
    ("s_near.jpg", "God Came Near and Remained", "Pastor Catherine", "20 December 2026", "god-came-near-and-remained"),
    ("s_first.jpg", "God Came to Us First", "Pastor Derek", "13 December 2026", "god-came-to-us-first"),
    ("s_finish.jpg", "Finishing Well", "Pastor Glen Lim", "6 December 2026", "finishing-well"),
    ("s_altar.jpg", "Rebuild the Altar", "Rev. Dr. Naomi Dowdy", "29 November 2026", "rebuild-the-altar"),
    ("s_excellence.jpg", "Pursuing God-Honouring Excellence", "Pastor Catherine", "22 November 2026", "pursuing-god-honouring-excellence"),
]
TEAM = [
    ("glen.jpg", "Rev. Glen Lim", "Senior Pastor"), ("peter.jpg", "Ps. Peter Lui", "Mentor Pastor"), ("derek.jpg", "Ps. Derek Foo", "Associate Pastor"),
    ("catherine.jpg", "Rev. Catherine Chan", "Director of Care Cells"), ("raymond.jpg", "Rev. Raymond Loh", "Regional Pastor (Chinese)"), ("esther.jpg", "Rev. Esther Cin", "Regional Pastor (Myanmar)"),
    ("toochong.jpg", "Ps. Tan Too Chong", "Teochew Pastor"), ("samantha.jpg", "Ps. Samantha Koh", "Youth Pastor"), ("celine.jpg", "Rev. Celine Tan", "Children's Pastor"),
    ("monica.jpg", "Rev. Monica Choo", "Missions Pastor and Director, Elim Community Services"),
]


def sermon_card(im, t, who, when, slug):
    return f'<a class="vcard" href="https://elimchurch.org.sg/{slug}/" rel="noopener"><div class="vthumb photo"><img src="img/{im}" alt=""></div><b>{t}</b><span>{who} · {when}</span></a>'


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "img").mkdir(parents=True)
    for f in SRC.iterdir():
        shutil.copy(f, OUT / "img" / f.name)
    (OUT / "style.css").write_text(CSS)
    (OUT / "app.js").write_text(JS + base.CHECKLIST_JS)

    # ---------- HOME ----------
    slides = [
        ("hero.jpg", "Welcome to Elim Church", "A Spirit-filled people and a Spirit-filled church, reaching the spiritually unresolved, here and beyond.", ("plan-a-visit.html", "Join us this Sunday"), ("watch.html", "Latest sermon")),
        ("s_near.jpg", "God Came Near and Remained", "Our latest sermon, by Pastor Catherine, 20 December 2026.", ("watch.html", "Watch sermons"), ("services.html", "Service times")),
        ("building.jpg", "Since 1928", "Singapore's oldest Assemblies of God church, on Serangoon Road since 1937.", ("history.html", "Our history"), ("plan-a-visit.html", "Plan a visit")),
    ]
    sl = "".join(f'''<div class="slide{' on' if i == 0 else ''}"><img src="img/{im}" alt=""><div class="cap"><div><h1>{h}</h1><p>{p}</p></div><div class="ctas"><a class="btn white" href="{a[0]}">{a[1]}{icon("chev")}</a><a class="btn glass" href="{b[0]}">{b[1]}</a></div></div></div>''' for i, (im, h, p, a, b) in enumerate(slides))
    dots = "".join(f'<button class="dot{" on" if i == 0 else ""}" aria-label="Slide {i+1}"></button>' for i in range(len(slides)))
    exps = [
        ("church", "English services", "Sundays at 9am and 11am, at 1079 Serangoon Road.", "services.html", "Service times"),
        ("chinese", "Mandarin, Teochew, Myanmar", "Mandarin and Myanmar on Sundays at 11am, Teochew on Saturdays at 11am.", "congregations.html", "Our congregations"),
        ("child", "Ekids and Radi8", "Kids and youth programmes run during the 11am service.", "ministries.html#ekids", "For families"),
        ("heart", "Care Cells", "Mini-churches that meet every Friday across Singapore.", "ministries.html#care-cells", "Find a Care Cell"),
    ]
    ex = "".join(f'<div class="exp">{icon(ic)}<h3>{t}</h3><p>{d}</p><a href="{h}">{l}{icon("chev")}</a></div>' for ic, t, d, h, l in exps)
    cc = "".join(f'<a class="ccard" href="https://elimchurch.org.sg/{slug}/" rel="noopener"><div class="pic wide"><img src="img/{im}" alt=""></div><b>{t}</b><span>{who} · {when}</span></a>' for im, t, who, when, slug in SERMONS[1:])
    home = f'''
<section class="welcome-hero">
  <img src="img/welcome.jpg" alt="Sunday worship at Elim Church" class="bg">
  <svg class="curve" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true"><path d="M0 0H1440V0C1130 0 830 18 720 78C610 18 310 0 0 0Z" fill="#fff"/></svg>
  <div class="wrap">
    <h1>Welcome to<br>Elim Church</h1>
    <p>A Spirit-filled people, and a Spirit-filled church, reaching and impacting the spiritually unresolved, here and beyond</p>
    <a class="square" href="events.html">Explore Our Upcoming Events</a>
  </div>
</section>
<section class="block center"><div class="wrap">
  <h2>Find the right experience for you</h2>
  <p class="sub">Four congregations, one church family. There's a place for you at Elim.</p>
  <div class="exps">{ex}</div>
</div></section>
<section class="block tint"><div class="wrap sermon">
  <div class="thumb"><img src="img/s_near.jpg" alt=""><a class="playbtn" href="https://elimchurch.org.sg/god-came-near-and-remained/" rel="noopener" aria-label="Read the sermon">{icon("play")}</a></div>
  <div><div class="kicker">Pastor Catherine · 20 December 2026</div><h2>God Came Near and Remained</h2><p class="sub left">This Christmas, a message on the God who came to be with us, and stays.</p><div class="ctas"><a class="btn" href="watch.html">All sermons</a><a class="btn ghost" href="{YOUTUBE}" rel="noopener">YouTube channel</a></div></div>
</div></section>
<section class="block"><div class="wrap">
  <div class="rowhead"><div><h2>Recent sermons</h2><p class="sub left">Catch up on the messages from recent Sundays.</p></div><div class="scrollbtns"><button class="arrow small" data-scroll="-1" aria-label="Scroll left">{icon("left")}</button><button class="arrow small" data-scroll="1" aria-label="Scroll right">{icon("chev")}</button></div></div>
  <div class="hscroll" id="hscroll">{cc}</div>
</div></section>
<section class="block tint"><div class="wrap">
  <h2 class="c">Upward, Inward, Forward, Outward</h2>
  <p class="sub">How we grow together as a church.</p>
  <div class="four">
    <div><b>Growing Upward</b><p>In worship and celebration.</p></div>
    <div><b>Growing Inward</b><p>In faith and commitment.</p></div>
    <div><b>Going Forward</b><p>In love and unity.</p></div>
    <div><b>Glowing Outward</b><p>In ministry and evangelism.</p></div>
  </div>
</div></section>
''' + mapblock("Find us on Serangoon Road") + f'''
<section class="cta"><div class="wrap"><h2>We'd love to welcome you</h2><p>English services {TIMES} · 1079 Serangoon Road</p><a class="btn white" href="plan-a-visit.html">Plan your visit{icon("chev")}</a></div></section>'''
    page("index.html", "Welcome", home)

    # ---------- PLAN A VISIT ----------
    visit = hero("Plan a visit", "Your first Sunday at Elim", "Everything you need to know before you come. All guests are welcome.", "hero.jpg") + f'''
<section class="block"><div class="wrap facts">
  <div class="fact">{icon("clock")}<h3>When</h3><p>English: Sundays 9am and 11am. Services run no more than 90 minutes.</p></div>
  <div class="fact">{icon("train")}<h3>By MRT</h3><p>Boon Keng MRT (North-East Line), Exit A. Walk 8 to 10 minutes along Serangoon Road.</p></div>
  <div class="fact">{icon("pin")}<h3>By bus</h3><p>Buses 13, 23, 31, 64, 65, 125, 133, 140, 147, 857, 985. Stop 60141 (opposite Bendemeer Primary) or 60139.</p></div>
  <div class="fact">{icon("car")}<h3>By car</h3><p>Drop-off and parking on site. Height limit 2.2 metres.</p></div>
</div></section>''' + mapblock("Getting here") + f'''
<section class="block tint"><div class="wrap">
  <h2 class="c">What to expect</h2>
  <div class="steps">
    <div><span>1</span><h3>Bring the family</h3><p>Ekids and Radi8 Passionate Generation run during the 11am service. Drop your children off with our volunteers at level 4.</p></div>
    <div><span>2</span><h3>Worship and the Word</h3><p>Live worship, announcements and a sermon, in no more than 90 minutes.</p></div>
    <div><span>3</span><h3>Holy Communion</h3><p>We share Holy Communion on the first Sunday of every month.</p></div>
    <div><span>4</span><h3>Say hello</h3><p>After the service, visit our Welcome Centre to meet our pastors and leaders over refreshments.</p></div>
  </div>
</div></section>
<section class="block"><div class="wrap split">
  <div><h2>Let us know you're coming</h2><p class="sub left">Tell us a little about you, and we'll be ready to welcome you.</p></div>
  {form('<label>Your name<input required></label><label>Email or phone<input required></label><label>Which service?<select><option>Sunday 9am English</option><option>Sunday 11am English</option><option>Sunday 11am Mandarin</option><option>Sunday 11am Myanmar</option><option>Saturday 11am Teochew</option></select></label><label>Bringing children?<select><option>No</option><option>Yes</option></select></label>', "Send", "Thank you! We look forward to welcoming you.")}
</div></section>'''
    page("plan-a-visit.html", "Plan a visit", visit)

    # ---------- SERVICES ----------
    rows = [
        ("Sunday", "9:00 AM", "English Service", ""), ("Sunday", "11:00 AM", "English Service", "With Ekids and Radi8 Passionate Gen"),
        ("Sunday", "11:00 AM", "Mandarin Service", "华语崇拜"), ("Sunday", "11:00 AM", "Elim Myanmar Christian Family", "Myanmar service"),
        ("Saturday", "11:00 AM", "Teochew Service", "潮州话崇拜"), ("Wednesday", "7:30 PM", "Miracle Moments @ Elim", "Prayer meeting, English, Mandarin and children"),
    ]
    cards = "".join(f'<div class="scard"><div class="day">{d}</div><div class="time">{t}</div><h3>{n}</h3><p>{s}</p></div>' for d, t, n, s in rows)
    services = hero("Service times", "Worship with us", "English, Mandarin, Myanmar and Teochew services every weekend.", "hero.jpg") + f'''
<section class="block"><div class="wrap"><div class="svc">{cards}</div>
<p class="note">Holy Communion is on the first Sunday of every month.</p></div></section>
<section class="block tint"><div class="wrap split">
  <div class="roundpic"><img src="img/building.jpg" alt="Elim Church building"></div>
  <div><h2>Children and youth</h2><p class="body">Ekids (ages 2 to 10) and Radi8 Passionate Generation (ages 11 to 16) run during the 11am Sunday service. Radi8 Tertiary meets on Saturdays at 3:30pm.</p><div class="ctas"><a class="btn" href="ministries.html#ekids">Ekids</a><a class="btn ghost" href="ministries.html#radi8">Radi8 Youth</a></div></div>
</div></section>''' + mapblock("Find us")
    page("services.html", "Service times", services, "services.html")

    # ---------- CONGREGATIONS ----------
    cong = hero("Congregations", "One church, many languages", "Mandarin, Teochew and Myanmar congregations worship alongside our English services.", "hero.jpg") + f'''
<section class="block"><div class="wrap grid3">
  <div class="gcard person"><img src="img/raymond.jpg" alt="Rev. Raymond Loh"><h2 class="h3">华语崇拜 Mandarin</h2><p>Sundays 11am. Led by Rev. Raymond Loh, Regional Pastor (Chinese).</p></div>
  <div class="gcard person"><img src="img/toochong.jpg" alt="Ps. Tan Too Chong"><h2 class="h3">潮州话崇拜 Teochew</h2><p>Saturdays 11am. Led by Ps. Tan Too Chong, Teochew Pastor.</p></div>
  <div class="gcard person"><img src="img/esther.jpg" alt="Rev. Esther Cin"><h2 class="h3">Elim Myanmar Christian Family</h2><p>Sundays 11am. Led by Rev. Esther Cin, Regional Pastor (Myanmar).</p></div>
</div></section>''' + mapblock("Find us", tint=True)
    page("congregations.html", "Congregations", cong)

    # ---------- SERMONS ----------
    watch = hero("Sermons", "Hear God's Word", "Recent messages from our Sunday services.", "s_finish.jpg") + f'''
<section class="block"><div class="wrap"><div class="grid3">{"".join(sermon_card(*s) for s in SERMONS)}</div>
<div class="center" style="margin-top:32px"><a class="btn" href="{YOUTUBE}" rel="noopener">Watch on YouTube</a></div></div></section>'''
    page("watch.html", "Sermons", watch, "watch.html")

    # ---------- ABOUT ----------
    team = "".join(f'<div class="tperson"><img src="img/{im}" alt="{n}"><b>{n}</b><span>{r}</span></div>' for im, n, r in TEAM)
    about = hero("Who we are", "A legacy of faith and community", "A Spirit-filled people and a Spirit-filled church, reaching and impacting the spiritually unresolved, here and beyond.", "board.jpg") + f'''
<section class="block"><div class="wrap">
  <h2 class="c">How we grow together</h2>
  <div class="four">
    <div><b>Growing Upward</b><p>In worship and celebration: a lifestyle of worship and devotion to God.</p></div>
    <div><b>Growing Inward</b><p>In faith and commitment: obeying Jesus's teachings and walking by faith.</p></div>
    <div><b>Going Forward</b><p>In love and unity: serving one another and keeping the unity of the Spirit.</p></div>
    <div><b>Glowing Outward</b><p>In ministry and evangelism: reaching the lost and making disciples.</p></div>
  </div>
</div></section>
<section class="block tint" id="team"><div class="wrap">
  <h2 class="c">Our leadership</h2><p class="sub">Led by Rev. Glen Lim, Senior Pastor.</p>
  <div class="tgrid">{team}</div>
</div></section>
<section class="block"><div class="wrap center"><h2>Our story since 1928</h2><p class="sub">From a village church to Singapore's oldest Assemblies of God church.</p><div class="ctas" style="justify-content:center"><a class="btn" href="history.html">Read our history</a></div></div></section>'''
    page("about.html", "Who we are", about, "about.html")

    # ---------- HISTORY ----------
    history = hero("Our history", "Honouring the past, building the future", "The first Assemblies of God church in Singapore.", "building.jpg") + f'''
<section class="block"><div class="wrap">
  <div class="timeline">
    <div class="tl"><b>1928</b><div><h2 class="h3">A village church</h2><p>Missionaries Rev. Cecil M. and Edith Jackson arrive in Singapore and start a village church, the first Assemblies of God church in Singapore.</p></div></div>
    <div class="tl"><b>1937</b><div><h2 class="h3">1079 Serangoon Road</h2><p>Rev. and Mrs. Lawrence McKinney secure a bungalow among coconut trees and name it Elim, after the oasis of Exodus 15:27. It is dedicated on 20 October 1939.</p><img src="img/history1937.jpg" alt="Elim's original bungalow"></div></div>
    <div class="tl"><b>1941</b><div><h2 class="h3">Faithful through the war</h2><p>When most missionaries are evacuated, lay leaders keep the church's morning and evening services going until the war ends.</p></div></div>
    <div class="tl"><b>1973</b><div><h2 class="h3">A new church building</h2><p>The first two-storey church building is built.</p><img src="img/history1973.jpg" alt="Elim's 1973 building"></div></div>
    <div class="tl"><b>2002</b><div><h2 class="h3">Today's home</h2><p>The current four-storey church building is completed.</p><img src="img/building.jpg" alt="Elim's current building"></div></div>
  </div>
</div></section>'''
    page("history.html", "Our history", history)

    # ---------- MINISTRIES ----------
    mins = hero("Ministries", "Connect, serve and grow", "From children to adults, there's a place for you to be part of God's work.", "board.jpg") + f'''
<section class="block" id="care-cells"><div class="wrap split">
  <div class="roundpic person"><img src="img/catherine.jpg" alt="Rev. Catherine Chan"></div>
  <div><div class="kicker">Fridays · 7:30pm · Various locations</div><h2>Care Cells</h2><p class="body">Launched in 2008, every Care Cell is a "mini-church" that meets weekly for connecting in friendship, caring for one another, and communing with Jesus through worship, the Word and prayer.</p><p class="sig">Led by Rev. Catherine Chan, Director of Care Cells</p></div>
</div></section>
<section class="block tint" id="ekids"><div class="wrap split rev">
  <div><div class="kicker">Sundays · 11am · Level 4</div><h2>Ekids</h2><p class="body">Dedicated teachers who love God and love kids. Ekids Junior (ages 2 to 6) enjoy praise, Bible lessons and creative activities. Ekids Warriors (ages 7 to 10) meet as a large group, then in small groups to apply Bible truths.</p><p class="sig">Led by Rev. Celine Tan, Children's Pastor</p></div>
  <div class="roundpic person"><img src="img/celine.jpg" alt="Rev. Celine Tan"></div>
</div></section>
<section class="block" id="radi8"><div class="wrap split">
  <div class="roundpic person"><img src="img/samantha.jpg" alt="Ps. Samantha Koh"></div>
  <div><div class="kicker">Passionate in faith · Compassionate in service</div><h2>Radi8 Youth</h2><p class="body">Like a city on a hill, Radi8 aspires to radiate the presence and glory of God. Passionate Gen (ages 11 to 16) meets during the 11am Sunday service, and Radi8 Tertiary meets on Saturdays at 3:30pm, with camps and outdoor adventures too.</p><p class="sig">Led by Ps. Samantha Koh, Youth Pastor</p></div>
</div></section>
<section class="block tint"><div class="wrap grid3">
  <div class="fact">{icon("heart")}<h2 class="h3">Family Life</h2><p>God-focused, home-centred, church-supported: pre-marital counselling, marriage enrichment, support groups and parenting courses.</p></div>
  <div class="fact">{icon("church")}<h2 class="h3">Hospitality and E-Café</h2><p>Our Welcome Centre greets new guests after the service. E-Café serves meals on the 2nd and 4th Sunday, 9:30 to 11:30am.</p></div>
  <div class="fact">{icon("screen")}<h2 class="h3">Worship</h2><p>Leading the congregation in meaningful worship through music and prayer.</p></div>
</div></section>
<section class="block" id="missions"><div class="wrap split rev">
  <div><div class="kicker">Here and beyond</div><h2>Missions and Elim Community Services</h2><p class="body">Reaching out to win the lost and make disciples, locally and overseas.</p><p class="sig">Led by Rev. Monica Choo, Missions Pastor and Director, Elim Community Services</p><div class="ctas"><a class="btn" href="give.html">Support missions</a></div></div>
  <div class="roundpic person"><img src="img/monica.jpg" alt="Rev. Monica Choo"></div>
</div></section>'''
    page("ministries.html", "Ministries", mins, "ministries.html")

    # ---------- EVENTS ----------
    events = hero("Weekly gatherings", "What's on at Elim", "Join us during the week as well as on Sundays.", "hero.jpg") + f'''
<section class="block"><div class="wrap"><div class="events">
  <div class="ev"><div class="date"><b>Wednesdays<br>7:30pm</b></div><div><h2 class="h3">Miracle Moments @ Elim</h2><p>Prayer meeting in English and Mandarin, with a children's session.</p></div><a class="btn ghost" href="plan-a-visit.html">Plan a visit</a></div>
  <div class="ev"><div class="date"><b>Fridays<br>7:30pm</b></div><div><h2 class="h3">Elim Care Cells</h2><p>Mini-churches meeting at various locations across Singapore.</p></div><a class="btn ghost" href="ministries.html#care-cells">Care Cells</a></div>
  <div class="ev"><div class="date"><b>Saturdays<br>3:30pm</b></div><div><h2 class="h3">Radi8 Tertiary and Care Cells</h2><p>For tertiary students and young adults.</p></div><a class="btn ghost" href="ministries.html#radi8">Radi8 Youth</a></div>
  <div class="ev"><div class="date"><b>2nd &amp; 4th Sunday</b></div><div><h2 class="h3">E-Café</h2><p>Meals and fellowship, 9:30 to 11:30am at the level 1 canteen.</p></div><a class="btn ghost" href="ministries.html">Ministries</a></div>
  <div class="ev"><div class="date"><b>1st Sunday</b></div><div><h2 class="h3">Holy Communion</h2><p>Shared at our services on the first Sunday of every month.</p></div><a class="btn ghost" href="services.html">Services</a></div>
</div></div></section>'''
    page("events.html", "Weekly gatherings", events)

    # ---------- GIVE ----------
    give = hero("Give", "Honour and worship God through giving", "Giving is a vital part of the Christian faith. Thank you for supporting Elim's work, locally and overseas.", "hero.jpg") + f'''
<section class="block"><div class="wrap grid3">
  <div class="fact">{icon("phone")}<h2 class="h3">PayNow</h2><p>Tithes and offerings: UEN 196200166K001<br>Missions pledges: UEN 196200166K002 (reference MP plus the last 4 characters of your NRIC)</p></div>
  <div class="fact">{icon("mail")}<h2 class="h3">Bank transfer</h2><p>Tithes and offerings to OCBC, missions pledges to UOB, in the name of Elim Church Assembly of God. Account numbers as on our current Give page.</p></div>
  <div class="fact">{icon("church")}<h2 class="h3">Cheque</h2><p>Crossed cheque to "Elim Church Assembly of God", mailed to {ADDR}. You can also give at the boxes at each entrance.</p></div>
</div></section>
<section class="block tint"><div class="wrap center"><p class="verse">"Each of you should give what you have decided in your heart to give, not reluctantly or under compulsion, for God loves a cheerful giver."</p><p class="sub">2 Corinthians 9:7 (NIV)</p></div></section>'''
    page("give.html", "Give", give, "give.html")

    # ---------- CONTACT ----------
    contact = hero("Contact", "We're here to help", "Have a question, comment or concern? Get in touch.", "building.jpg") + f'''
<section class="block"><div class="wrap split">
  <div class="facts one">
    <div class="fact">{icon("phone")}<h2 class="h3">Call or WhatsApp</h2><p>Call 6298 2204<br><a class="inline" href="{WHATSAPP}" rel="noopener">WhatsApp 6298 2664</a></p></div>
    <div class="fact">{icon("mail")}<h2 class="h3">Email</h2><p>general.office@elimchurch.org.sg</p></div>
    <div class="fact">{icon("pin")}<h2 class="h3">Visit</h2><p>{ADDR}</p></div>
  </div>
  {form('<label>Your name<input required></label><label>Email<input type="email" required></label><label>Phone<input></label><label>Message<textarea rows="5" required></textarea></label><label class="check"><input type="checkbox" required> I agree to Elim Church keeping my details to contact me, as described in its Data Protection Policy.</label>', "Send", "Thank you so much for reaching out. We'll get back to you soon.")}
</div></section>''' + mapblock("Find us", tint=True)
    page("contact.html", "Contact", contact)

    base.finish_site(OUT, ELIM_CFG, page)
    subprocess.run(["convert", str(OUT / "img" / "icon.png"), "-resize", "192x192", "-background", "white", "-flatten", str(OUT / "favicon.png")], check=True)
    (OUT / "img" / "icon.png").unlink()


CSS = base.CSS.replace(
    ':root{--green:#1e3f23;--green2:#2b4731;--leaf:#22752f;--mist:#eef2ee;--ink:#1a1b1f;--mute:#5d6c64;--line:#e3e8e3;--paper:#fff;--font:"DM Sans",-apple-system,"Segoe UI",Roboto,sans-serif}',
    ':root{--green:#311f1f;--green2:#4a3230;--leaf:#8a5e52;--mist:#eee8e5;--ink:#2a1d1c;--mute:#6b5d5a;--line:#e6ddd9;--paper:#fff;--rose:#b08a7f;--font:"Nunito",-apple-system,"Segoe UI",Roboto,sans-serif;--serif:"Marcellus",Georgia,serif}'
) + base.CHECKLIST_CSS + r"""
h1,h2,.cap h1,.cap h2,.pagehero h1,.scard .time,.verse,.four b,.tl b{font-family:var(--serif);font-weight:400;letter-spacing:0}
.announce{background:linear-gradient(90deg,#eee8e5,#d9c3bb);color:#311f1f}
.logo img{height:44px}
.dhead img{height:40px}
.flogo{background:none;padding:0;height:48px}
.foot{background:#2a1a1a}
.carousel,.pagehero,.cta{background:#311f1f}
.pagehero:after{background:linear-gradient(180deg,rgba(49,31,31,.25),rgba(49,31,31,.82))}
.pagehero .kicker,.kicker.light{color:#e9cfc6}
.live{background:#b3261e}
.exp .i,.fact .i{color:var(--leaf)}
.vthumb.photo{padding:0;overflow:hidden}
.thumb .playbtn{left:auto;top:auto;right:18px;bottom:18px;transform:none;width:60px;height:60px}
.vthumb.photo img{width:100%;height:100%;object-fit:cover}
.ccard .pic.wide{aspect-ratio:16/9}
.four{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin-top:36px;text-align:left}
.four div{background:#fff;border-radius:16px;padding:24px;border:1px solid var(--line)}
.four b{display:block;font-size:22px;color:var(--green)}
.four p{color:var(--mute);margin-top:6px}
.tgrid{display:grid;grid-template-columns:repeat(5,1fr);gap:18px;margin-top:32px}
.tperson img{width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:14px}
.tperson b{display:block;margin-top:10px}
.tperson span{color:var(--mute);font-size:14px}
.roundpic.person{aspect-ratio:3/4;max-width:380px}
.gcard.person img{aspect-ratio:3/4}
.timeline{display:grid;gap:28px;max-width:860px;margin:0 auto}
.tl{display:grid;grid-template-columns:120px 1fr;gap:24px;border-left:3px solid var(--rose);padding-left:24px}
.tl b{font-size:34px;color:var(--green)}
.tl p{color:var(--mute);margin-top:4px}
.tl img{margin-top:14px;border-radius:14px;max-width:520px;width:100%}
.scard .day{font-size:13px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--leaf)}
.form .check{display:flex;gap:10px;align-items:flex-start;font-weight:400;color:var(--mute)}
.form .check input{margin-top:4px;width:18px;height:18px}
a.inline{text-decoration:underline;text-underline-offset:3px;display:inline-block;padding:4px 0}

.welcome-hero{position:relative;min-height:min(86vh,760px);display:flex;align-items:center;justify-content:center;text-align:center;color:#fff;background:#311f1f;overflow:hidden}
.welcome-hero > img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 35%}
.welcome-hero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(49,31,31,.15) 0%,rgba(49,31,31,.35) 45%,rgba(49,31,31,.92) 100%)}
.welcome-hero .curve{position:absolute;left:0;top:-1px;width:100%;height:clamp(40px,6vw,90px);z-index:2}
.welcome-hero .wrap{position:relative;z-index:3;padding-top:140px;padding-bottom:110px;max-width:1180px}
.welcome-hero h1{font-family:var(--serif);font-weight:400;font-size:clamp(48px,7.4vw,96px);line-height:1;letter-spacing:0;text-shadow:0 2px 24px rgba(0,0,0,.35)}
.welcome-hero p{font-size:clamp(17px,1.7vw,22px);max-width:1000px;margin:22px auto 0;text-shadow:0 1px 12px rgba(0,0,0,.4)}
.welcome-hero .square{display:inline-block;margin-top:30px;background:#fff;color:#311f1f;padding:18px 40px;letter-spacing:.14em;font-size:15px;font-weight:600}
.welcome-hero .square:hover{background:#eee8e5}
@media(max-width:600px){.welcome-hero{min-height:640px}.welcome-hero .wrap{padding-top:110px;padding-bottom:80px}.welcome-hero .square{display:block;padding:18px 20px}}
@media(max-width:960px){.four{grid-template-columns:1fr 1fr}.tgrid{grid-template-columns:repeat(3,1fr)}}
@media(max-width:600px){.four{grid-template-columns:1fr}.tgrid{grid-template-columns:1fr 1fr}.tl{grid-template-columns:1fr;gap:6px}}
"""

JS = base.JS.replace(base.JS[base.JS.index("const PAGES=["):base.JS.index("];", base.JS.index("const PAGES=["))+2], """const PAGES=[
 ['Plan a visit','plan-a-visit.html','first time new parking kids directions mrt bus boon keng'],
 ['Service times','services.html','sunday 9am 11am english worship communion'],
 ['Mandarin, Teochew and Myanmar','congregations.html','chinese mandarin teochew myanmar 华语 潮州'],
 ['Sermons','watch.html','sermon video youtube message'],
 ['Care Cells','ministries.html#care-cells','cell group small group friday'],
 ['Ekids','ministries.html#ekids','children kids sunday school'],
 ['Radi8 Youth','ministries.html#radi8','youth teens tertiary young people'],
 ['Weekly gatherings','events.html','prayer meeting miracle moments wednesday e-cafe events'],
 ['Who we are','about.html','vision values leadership pastors team'],
 ['Our history','history.html','1928 history heritage building'],
 ['Give','give.html','give tithe offering paynow donate missions pledge'],
 ['Contact us','contact.html','contact phone whatsapp email'],
];""")

if __name__ == "__main__":
    build()
    print("built", sorted(p.name for p in OUT.glob("*.html")))
