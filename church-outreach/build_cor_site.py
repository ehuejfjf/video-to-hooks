"""Build a multi-page, Elevation-style concept website for Chapel of the Resurrection (Anglican).

Reuses the layout, icons and scripts from build_htc_site.py, restyled in COR's own
brand: red logo, charcoal and gold, Playfair Display headings and Raleway text.
Facts come from cor.org.sg (checked Dec 2026). Unconfirmed details show a yellow
"to confirm" tag. Output: mockups/chapel-of-the-resurrection-full/

Run: python3 build_cor_site.py
"""
from pathlib import Path
import build_htc_site as base
from build_htc_site import icon

OUT = Path(__file__).parent / "mockups" / "chapel-of-the-resurrection-full"
TBC = base.TBC

ADDR = "1 Francis Thomas Drive, #02-17, Singapore 359340"
MAPQ = "Chapel+of+the+Resurrection+1+Francis+Thomas+Drive+Singapore+359340"
MAP_EMBED = f"https://maps.google.com/maps?q={MAPQ}&z=16&output=embed"
MAP_LINK = f"https://www.google.com/maps/search/?api=1&query={MAPQ}"
DIR_LINK = f"https://www.google.com/maps/dir/?api=1&destination={MAPQ}"
YOUTUBE = "https://www.youtube.com/c/ChapeloftheResurrectionSingapore"
TIMES = "Saturdays 4:30pm · Sundays 10am"

NAV_TOP = [("give.html", "Give"), ("groups.html", "Groups"), ("serve.html", "Serve"), ("events.html", "Events"), ("about.html", "About")]
DRAWER = [
    ("Get started", [("plan-a-visit.html", "Plan a visit"), ("services.html", "Services"), ("watch.html", "Watch online"), ("chinese.html", "中文部 Chinese Department")]),
    ("Grow", [("groups.html", "Cell groups"), ("learn.html", "Christian education"), ("events.html", "Events")]),
    ("Serve", [("serve.html", "Serve in a ministry"), ("community.html", "Community pastoring"), ("give.html", "Give")]),
    ("About", [("about.html", "Our story"), ("about.html#team", "Our team"), ("contact.html", "Contact us")]),
]

COR_CFG = {
    "base": "https://www.cor.org.sg/",
    "site": "Chapel of the Resurrection",
    "logo_crop": "400x400+0+0",
    "desc": {
        "index.html": "Chapel of the Resurrection is an Anglican church at St Andrew's Village, Potong Pasir. Join us on Saturdays at 4:30pm and Sundays at 10am.",
        "plan-a-visit.html": "Planning your first visit to Chapel of the Resurrection? Service times, directions from Potong Pasir MRT, buses, parking and Kingdom Kidz.",
        "services.html": "Services at Chapel of the Resurrection: Saturday Praise Service 4:30pm, Sunday Worship Service 10am, Mustard Seed youth service and Kingdom Kidz.",
        "watch.html": "Watch Chapel of the Resurrection's services live on YouTube, Saturdays 4:30pm and Sundays 10am.",
        "about.html": "Our story since 1979, the 3 C's of Communion, Common Life and Commission, and the clergy and pastors of Chapel of the Resurrection.",
        "groups.html": "Find a cell group at Chapel of the Resurrection, Potong Pasir.",
        "serve.html": "Serve at Chapel of the Resurrection: welcome, children, prayer, home visitation, missions, music, dance and media ministries.",
        "community.html": "Community pastoring at Chapel of the Resurrection: being good neighbours in Potong Pasir.",
        "learn.html": "Christian education at Chapel of the Resurrection, including St Peter's Hall and the Diocesan Certificate of Biblical Studies.",
        "events.html": "Upcoming events at Chapel of the Resurrection, Potong Pasir.",
        "give.html": "Ways to give to Chapel of the Resurrection.",
        "chinese.html": "复活堂中文部，St Andrew's Village, Potong Pasir。",
        "contact.html": "Contact Chapel of the Resurrection: call or WhatsApp 6289 7611, email cor@cor.org.sg, or send us a message.",
        "404.html": "Page not found.",
    },
    "jsonld": {
        "@context": "https://schema.org", "@type": "Church", "name": "Chapel of the Resurrection",
        "url": "https://www.cor.org.sg/", "telephone": "+65 6289 7611", "email": "cor@cor.org.sg",
        "address": {"@type": "PostalAddress", "streetAddress": "1 Francis Thomas Drive, #02-17", "postalCode": "359340", "addressCountry": "SG"},
        "sameAs": ["https://www.youtube.com/c/ChapeloftheResurrectionSingapore", "https://www.instagram.com/cor.anglican", "https://www.facebook.com/CORAnglican", "https://t.me/coranglican"],
    },
}


def page(fname, title, body, active=""):
    top = "".join(f'<a href="{h}" class="{"on" if h == active else ""}">{t}</a>' for h, t in NAV_TOP)
    drawer = "".join(
        f'<div class="dgroup"><div class="dlabel">{g}</div>' + "".join(f'<a href="{h}">{t}{icon("chev")}</a>' for h, t in items) + "</div>"
        for g, items in DRAWER
    )
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Chapel of the Resurrection (concept)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;1,500&family=Raleway:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="style.css"></head>
<body>
<div class="concept">Concept website prepared for Chapel of the Resurrection. Not the official website. Photos and logo are from the church's current site.</div>
<div class="announce"><div class="wrap"><span><b>New here?</b> Join us this weekend. {TIMES}.</span><a class="mini" href="plan-a-visit.html">Plan a visit</a></div></div>
<header class="top"><div class="wrap">
  <div class="left">
    <button class="iconbtn" data-open="drawer" aria-label="Open menu">{icon("menu")}</button>
    <a class="logo" href="index.html"><img src="img/logo.png" alt="Chapel of the Resurrection"><span class="lname">Chapel of the<br>Resurrection</span></a>
    <a class="live" href="watch.html"><i></i>LIVE</a>
  </div>
  <button class="search" data-open="search">{icon("search")}<span>Search</span></button>
  <nav class="right">{top}<a class="btn sm" href="plan-a-visit.html">Plan a visit</a></nav>
  <button class="iconbtn only-m" data-open="search" aria-label="Search">{icon("search")}</button>
</div></header>

<div class="overlay" id="drawer" hidden>
  <aside class="drawer">
    <div class="dhead"><img src="img/logo.png" alt="Chapel of the Resurrection"><button class="iconbtn" data-close aria-label="Close menu">{icon("close")}</button></div>
    <a class="btn wide" href="plan-a-visit.html">Plan a visit</a>
    {drawer}
    <div class="dfoot">{TIMES}<br>{ADDR}</div>
  </aside>
</div>

<div class="overlay" id="search" hidden>
  <div class="searchbox">
    <div class="sfield">{icon("search")}<input id="q" type="search" placeholder="Search Chapel of the Resurrection" autocomplete="off"><button class="iconbtn" data-close aria-label="Close search">{icon("close")}</button></div>
    <div id="results" class="results"></div>
  </div>
</div>

<main>{body}</main>

<footer class="foot"><div class="wrap">
  <div class="fgrid">
    <div><img class="flogo" src="img/logo.png" alt="Chapel of the Resurrection"><p>Not a perfect church, but one touched by Christ's love. Part of the Anglican Diocese of Singapore.</p></div>
    <div><b>Visit</b><a href="plan-a-visit.html">Plan a visit</a><a href="services.html">Services</a><a href="contact.html">Contact us</a></div>
    <div><b>Connect</b><a href="groups.html">Cell groups</a><a href="serve.html">Serve</a><a href="community.html">Community pastoring</a><a href="learn.html">Christian education</a></div>
    <div><b>Watch</b><a href="watch.html">Live and past sermons</a><a href="give.html">Give</a><a href="chinese.html">中文部</a></div>
  </div>
  <div class="fbottom"><a href="{MAP_LINK}" target="_blank" rel="noopener">{ADDR}</a><span>6289 7611</span><span class="soc"><a href="https://www.youtube.com/c/ChapeloftheResurrectionSingapore" target="_blank" rel="noopener">YouTube</a> · <a href="https://www.instagram.com/cor.anglican" target="_blank" rel="noopener">Instagram</a> · <a href="https://www.facebook.com/CORAnglican" target="_blank" rel="noopener">Facebook</a> · <a href="https://t.me/coranglican" target="_blank" rel="noopener">Telegram</a></span></div>
</div></footer>
<script src="app.js"></script>
</body></html>"""
    (OUT / fname).write_text(base.finalize(html, fname, COR_CFG))


def hero(kicker, title, sub, img):
    return f'<section class="pagehero"><img src="img/{img}" alt=""><div class="wrap"><div class="kicker">{kicker}</div><h1>{title}</h1><p>{sub}</p></div></section>'


def mapblock(title="Find us", tint=False):
    return f'''<section class="block{' tint' if tint else ''}"><div class="wrap">
  <div class="rowhead"><div><h2>{title}</h2><p class="sub left">St Andrew's Village, {ADDR} · Potong Pasir MRT (NE10)</p></div><div class="ctas" style="margin-top:0"><a class="btn" href="{DIR_LINK}" target="_blank" rel="noopener">Get directions</a><a class="btn ghost" href="{MAP_LINK}" target="_blank" rel="noopener">Open in Google Maps</a></div></div>
  <div class="map"><iframe title="Map to Chapel of the Resurrection" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
</div></section>'''


def form(fields, button, thanks):
    return f'<form class="form" data-form>{fields}<button class="btn" type="submit">{button}</button><p class="thanks" hidden>{thanks}</p></form>'


SERVICE_OPTS = "<option>Saturday Praise Service, 4:30pm</option><option>Sunday Worship Service, 10am</option><option>Mustard Seed Service (youth), Sunday 10am</option>"


def build():
    import shutil
    for f in OUT.glob("*.html"):
        f.unlink()
    (OUT / "style.css").write_text(CSS + base.CHECKLIST_CSS + COR_A11Y)
    (OUT / "app.js").write_text(JS + base.CHECKLIST_JS)

    # HOME
    slides = [
        ("hero.jpg", "Welcome to Chapel of the Resurrection", "Not a perfect church, but one touched by Christ's love.", ("plan-a-visit.html", "Join us this weekend"), ("watch.html", "Watch online")),
        ("youthgroup.jpg", "Mustard Seed Service", "Our youth service for ages 13 to 26. Sundays at 10am.", ("services.html#youth", "Find out more"), ("plan-a-visit.html", "Plan a visit")),
        ("community.jpg", "Be a good neighbour", "Building bridges, helping the needy and winning hearts for Jesus in Potong Pasir.", ("community.html", "Community pastoring"), ("serve.html", "Serve with us")),
    ]
    sl = "".join(f'''<div class="slide{' on' if i == 0 else ''}"><img src="img/{im}" alt=""><div class="cap"><div><h1>{h}</h1><p>{p}</p></div><div class="ctas"><a class="btn white" href="{a[0]}">{a[1]}{icon("chev")}</a><a class="btn glass" href="{b[0]}">{b[1]}</a></div></div></div>''' for i, (im, h, p, a, b) in enumerate(slides))
    dots = "".join(f'<button class="dot{" on" if i == 0 else ""}" aria-label="Slide {i+1}"></button>' for i in range(len(slides)))
    exps = [
        ("church", "Saturday Praise Service", "Saturdays at 4:30pm. Families and young adults, with kids' church.", "services.html#saturday", "Service details"),
        ("church", "Sunday Worship Service", "Sundays at 10am. Praise, Bible teaching and ministry.", "services.html#sunday", "Service details"),
        ("heart", "Mustard Seed Service", "Our youth service, Sundays at 10am, for ages 13 to 26.", "services.html#youth", "For youth"),
        ("screen", "Watch online", "Both services stream live on our YouTube channel.", "watch.html", "Watch live"),
    ]
    ex = "".join(f'<div class="exp">{icon(ic)}<h3>{t}</h3><p>{d}</p><a href="{h}">{l}{icon("chev")}</a></div>' for ic, t, d, h, l in exps)
    conn = [("fellowship.jpg", "Cell groups", "groups.html"), ("dance.jpg", "Serve in a ministry", "serve.html"), ("community.jpg", "Community pastoring", "community.html"), ("prayer.jpg", "Christian education", "learn.html"), ("missions.jpg", "Missions", "serve.html#missions"), ("building.jpg", "Plan your first visit", "plan-a-visit.html")]
    cc = "".join(f'<a class="ccard" href="{h}"><div class="pic"><img src="img/{im}" alt=""></div><b>{t}</b><span>Learn more{icon("chev")}</span></a>' for im, t, h in conn)
    home = f'''
<section class="carousel" data-carousel>{sl}
  <button class="arrow prev" aria-label="Previous">{icon("left")}</button><button class="arrow next" aria-label="Next">{icon("chev")}</button>
  <div class="dots">{dots}</div>
</section>
<section class="block center"><div class="wrap">
  <h2>Find the right experience for you</h2>
  <p class="sub">Whether you join us in person or online, there's a place for you at COR.</p>
  <div class="exps">{ex}</div>
</div></section>
<section class="block tint"><div class="wrap sermon">
  <div class="thumb"><img src="img/worshipleader.jpg" alt=""><a class="playbtn" href="watch.html" aria-label="Watch">{icon("play")}</a></div>
  <div><div class="kicker">Livestream on YouTube</div><h2>Watch the latest service</h2><p class="sub left">Vibrant praise and worship, Bible teaching and ministry, every Saturday at 4:30pm and Sunday at 10am.</p><div class="ctas"><a class="btn" href="watch.html">Watch now</a><a class="btn ghost" href="watch.html#past">Past sermons</a></div></div>
</div></section>
<section class="block"><div class="wrap">
  <div class="rowhead"><div><h2>Discover more ways to connect</h2><p class="sub left">Communion with God, common life together, and commission to the world.</p></div><div class="scrollbtns"><button class="arrow small" data-scroll="-1" aria-label="Scroll left">{icon("left")}</button><button class="arrow small" data-scroll="1" aria-label="Scroll right">{icon("chev")}</button></div></div>
  <div class="hscroll" id="hscroll">{cc}</div>
</div></section>
<section class="block tint"><div class="wrap">
  <h2 class="c">A place for you and your family</h2>
  <p class="sub">Kingdom Kidz runs during both services, and youths have their own service and programme.</p>
  <div class="two">
    <a class="big" href="services.html#kids"><img src="img/kids.jpg" alt=""><div><b>Kingdom Kidz</b><span>Children's church, Saturdays and Sundays</span></div></a>
    <a class="big" href="services.html#youth"><img src="img/youth.jpg" alt=""><div><b>Mustard Seed Service</b><span>Youth, ages 13 to 26</span></div></a>
  </div>
</div></section>
''' + mapblock("Find us at St Andrew's Village") + f'''
<section class="cta"><div class="wrap"><h2>We'd love to welcome you</h2><p>{TIMES} · Potong Pasir</p><a class="btn white" href="plan-a-visit.html">Plan your visit{icon("chev")}</a></div></section>'''
    page("index.html", "Welcome", home)

    # PLAN A VISIT
    visit = hero("Plan a visit", "Your first weekend at COR", "Everything you need to know before you come. We can't wait to meet you.", "welcome.jpg") + f'''
<section class="block"><div class="wrap facts">
  <div class="fact">{icon("clock")}<h3>When</h3><p>Saturdays 4:30pm<br>Sundays 10am<br>Pre-service prayer starts 20 to 30 minutes earlier.</p></div>
  <div class="fact">{icon("pin")}<h3>Where</h3><p>St Andrew's Village<br>{ADDR}</p></div>
  <div class="fact">{icon("train")}<h3>By MRT or bus</h3><p>Potong Pasir MRT (NE10). Buses 8, 26, 31, 90, 90A, 142, 151, 154, 857, 966, 985.</p></div>
  <div class="fact">{icon("car")}<h3>By car</h3><p>Take PIE Exit 15. Parking details {TBC}</p></div>
</div></section>''' + mapblock("Getting here") + f'''
<section class="block tint"><div class="wrap">
  <h2 class="c">What to expect</h2>
  <div class="steps">
    <div><span>1</span><h3>A warm welcome</h3><p>Our welcome and hospitality team will greet you at the door and help you find a seat.</p></div>
    <div><span>2</span><h3>Kingdom Kidz</h3><p>Children's church runs at the same time as both main services, so the whole family is cared for.</p></div>
    <div><span>3</span><h3>Worship and the Word</h3><p>Vibrant praise and worship, Bible teaching and ministry. Holy Communion is on the 1st and 3rd weekend of each month.</p></div>
    <div><span>4</span><h3>Find your people</h3><p>Cell groups meet across Singapore every week. We'd love to help you find one.</p></div>
  </div>
</div></section>
<section class="block"><div class="wrap split">
  <div><h2>Let us know you're coming</h2><p class="sub left">Tell us a little about you, and a member of our team will be ready to welcome you.</p></div>
  {form(f'<label>Your name<input required></label><label>Email or phone<input required></label><label>Which service?<select>{SERVICE_OPTS}</select></label><label>Bringing children?<select><option>No</option><option>Yes</option></select></label>', "Send", "Thank you! We look forward to welcoming you.")}
</div></section>'''
    page("plan-a-visit.html", "Plan a visit", visit)

    # SERVICES
    svc = hero("Services", "Worship with us this weekend", "Three services every weekend, in person and online.", "sunday.jpg") + f'''
<section class="block" id="saturday"><div class="wrap split">
  <div class="roundpic"><img src="img/saturday.jpg" alt=""></div>
  <div><div class="kicker">Saturdays · 4:30pm</div><h2>Saturday Praise Service</h2><p class="body">Vibrant praise and worship, Bible teaching and ministry. An intergenerational gathering of families and young adults. Youths join the service, then have a one-hour youth programme (Yashab Youth Ministry) after it.</p><p class="body">Pre-service prayer starts at 4:10pm. Livestreamed on YouTube.</p></div>
</div></section>
<section class="block tint" id="sunday"><div class="wrap split rev">
  <div><div class="kicker">Sundays · 10am</div><h2>Sunday Worship Service</h2><p class="body">Vibrant praise and worship, Bible teaching and ministry for families and young adults. Youths join on the first Sunday of each month.</p><p class="body">Pre-service prayer starts at 9:30am. Livestreamed on YouTube.</p></div>
  <div class="roundpic"><img src="img/sunday.jpg" alt=""></div>
</div></section>
<section class="block" id="youth"><div class="wrap split">
  <div class="roundpic"><img src="img/youthgroup.jpg" alt=""></div>
  <div><div class="kicker">Sundays · 10am · Ages 13 to 26</div><h2>Mustard Seed Service</h2><p class="body">A worship service where youths encounter Jesus Christ in ways relevant to their generation. Expect dynamic praise and worship, fun-filled fellowship and Bible teaching made for young people.</p></div>
</div></section>
<section class="block tint" id="kids"><div class="wrap split rev">
  <div><div class="kicker">Saturdays and Sundays</div><h2>Kingdom Kidz</h2><p class="body">Children's church runs at the same time as both main services, so parents can worship while kids learn about Jesus in a fun, safe space.</p></div>
  <div class="roundpic"><img src="img/kids.jpg" alt=""></div>
</div></section>
<section class="block center"><div class="wrap"><h2>Holy Communion</h2><p class="sub">Celebrated at our services on the 1st and 3rd weekend of every month.</p></div></section>''' + mapblock("Find us", tint=True)
    page("services.html", "Services", svc)

    # WATCH
    watch = hero("Watch online", "Worship with us, wherever you are", "Our Saturday and Sunday services stream live on YouTube.", "worshipleader.jpg") + f'''
<section class="block"><div class="wrap">
  <div class="player"><img src="img/hall.jpg" alt=""><div class="pl"><a class="playbtn big" href="{YOUTUBE}" target="_blank" rel="noopener" aria-label="Watch on YouTube">{icon("play")}</a><b>Watch live on YouTube</b><span>{TIMES}</span></div></div>
</div></section>
<section class="block tint" id="past"><div class="wrap">
  <h2 class="c">Past sermons</h2><p class="sub">Catch up on recent messages. Titles and videos {TBC}</p>
  <div class="grid3">{"".join(f'<a class="vcard" href="{YOUTUBE}" target="_blank" rel="noopener"><div class="vthumb">{icon("play")}</div><b>Sermon title</b><span>Speaker · Date {TBC}</span></a>' for _ in range(3))}</div>
  <div class="center" style="margin-top:28px"><a class="btn" href="{YOUTUBE}" target="_blank" rel="noopener">See all on YouTube</a></div>
</div></section>'''
    page("watch.html", "Watch online", watch)

    # ABOUT
    clergy = ["Rev David Lee, Vicar", "Rev Lee Kong Kheng, Chinese Department", "Rev Joseph Goh, Church of the Epiphany (English)", "Rev Timothy Chow, Auxiliary Priest", "Rev Dr Jeremy-Joe Tan, Honorary Priest", "Ps Kelvin Chua, Sunday Worship Service", "Ps Loke Chi Shyan, Saturday Praise Service", "Ps Wendy Yong, Mustard Seed Service"]
    about = hero("Our story", "Not a perfect church, but one touched by Christ's love", "An Anglican church in Potong Pasir, part of the Diocese of Singapore.", "team.jpg") + f'''
<section class="block"><div class="wrap split">
  <div class="roundpic"><img src="img/history1979.jpg" alt="COR's early years"></div>
  <div><div class="kicker">Since 1979</div><h2>From 80 members to a family that plants churches</h2>
  <p class="body">Chapel of the Resurrection started in 1979 with just 80 members, to care for the students and staff of St Andrew's Junior College at Malan Road. Since then, the love of God has fuelled our growth, and COR has planted five churches and two extension centres.</p>
  <p class="body">In 2005 we moved with the college to St Andrew's Village in Potong Pasir. Today we are people from all walks of life, united by one goal: to proclaim and show the love of Jesus Christ to schools, communities and the nations.</p></div>
</div></section>
<section class="block green"><div class="wrap center">
  <div class="kicker light">The 3 C's</div>
  <h2 class="light">Three relationships shape our life together</h2>
  <div class="threec"><div><b>Communion</b><span>with God</span><p>We are God's beloved children.</p></div><div><b>Common Life</b><span>together</span><p>We are spiritual friends.</p></div><div><b>Commission</b><span>to the world</span><p>We are good neighbours.</p></div></div>
</div></section>
<section class="block" id="team"><div class="wrap">
  <h2 class="c">Our team</h2><p class="sub">Clergy and service pastors.</p>
  <div class="team">{"".join(f"<div>{c}</div>" for c in clergy)}</div>
</div></section>'''
    page("about.html", "Our story", about, "about.html")

    # GROUPS
    groups = hero("Cell groups", "Life is better together", "Cell groups are a support network for every stage of life.", "fellowship.jpg") + f'''
<section class="block"><div class="wrap">
  <p class="lead">Our cell groups meet every week at different places across Singapore. They're a great way to learn, pray and grow in faith with others, and to be known and cared for.</p>
  <div class="grid3">
    <div class="gcard"><img src="img/saturday.jpg" alt=""><h3>Saturday Praise Service groups</h3><p>Families and young adults who worship on Saturdays.</p></div>
    <div class="gcard"><img src="img/fellowship.jpg" alt=""><h3>Sunday Worship Service groups</h3><p>Groups for every age who worship on Sundays.</p></div>
    <div class="gcard"><img src="img/youthgroup.jpg" alt=""><h3>Youth groups</h3><p>For students and young people in Mustard Seed.</p></div>
  </div>
</div></section>
<section class="block tint"><div class="wrap split">
  <div><h2>Find your group</h2><p class="sub left">Tell us which service you attend and we'll connect you with a pastor and a cell group.</p></div>
  {form(f'<label>Your name<input required></label><label>Email or phone<input required></label><label>Which service do you attend?<select>{SERVICE_OPTS}</select></label>', "Connect me", "Thank you! A pastor will be in touch.")}
</div></section>'''
    page("groups.html", "Cell groups", groups, "groups.html")

    # SERVE
    mins = [
        ("welcome", "welcome.jpg", "Welcome and Hospitality", "Love meeting new people? Serve as an usher and help everyone feel at home."),
        ("children", "kidscraft.jpg", "Children", "Help build up our children to be men and women of faith. A willing heart is all you need."),
        ("prayer", "prayer.jpg", "Prayer", "To pray without ceasing is our vision. Join us if you have a burden to intercede."),
        ("visitation", "seniors.jpg", "Home Visitation", "Care for members by visiting them at home or in hospital."),
        ("missions", "missions.jpg", "Missions", "Short-term mission trips and longer-term missionary work, reaching the lost around the world."),
        ("music", "worshipleader.jpg", "Music", "Love God, love people and love music? Talk to us about an audition."),
        ("dance", "dance.jpg", "Dance", "Worship God through dance and movement. A dance background helps but isn't required."),
        ("media-tech", "mediatech.jpg", "Media-Tech", "Projection, video and sound: the team that brings church to people's homes."),
        ("media-comms", "mediacomms.jpg", "Media-Comms", "Plan and create communications for print and digital channels."),
    ]
    cards = "".join(f'<div class="gcard" id="{i}"><img src="img/{im}" alt=""><h3>{t}</h3><p>{d}</p></div>' for i, im, t, d in mins)
    serve = hero("Serve", "Use your gifts to serve", "Skills can be developed. A willing heart is what we look for.", "dance.jpg") + f'''
<section class="block"><div class="wrap"><div class="grid3">{cards}</div></div></section>
<section class="block tint"><div class="wrap split">
  <div><h2>I'd like to serve</h2><p class="sub left">Let us know where you'd like to help and we'll connect you with the team.</p></div>
  {form('<label>Your name<input required></label><label>Email or phone<input required></label><label>Ministry<select>' + "".join(f"<option>{t}</option>" for _, _, t, _ in mins) + '</select></label>', "Send", "Thank you! The ministry team will be in touch.")}
</div></section>'''
    page("serve.html", "Serve", serve, "serve.html")

    # COMMUNITY
    community = hero("Community pastoring", "Be a good neighbour", "Building bridges, making friends, helping the needy and winning hearts for Jesus.", "community.jpg") + f'''
<section class="block"><div class="wrap split">
  <div class="roundpic"><img src="img/community.jpg" alt=""></div>
  <div><div class="kicker">Our vision</div><h2>Communities of good neighbours</h2><p class="body">Communities of good neighbours who watch out for one another through acts of love that flow from knowing Christ and making Christ known.</p>
  <div class="net"><div><b>1</b><span>Prepared</span><p>Spiritually and practically.</p></div><div><b>2</b><span>Present</span><p>Physically, in our neighbourhood.</p></div><div><b>3</b><span>Provide</span><p>Materially, for those in need.</p></div></div></div>
</div></section>
<section class="block tint"><div class="wrap center"><h2>Our partners</h2><p class="sub">Good News Community Services, Potong Pasir Community Club, our fellow St Andrew's Village stakeholders (the 3 Anglican parishes, SAV schools and SA Hall), and local businesses.</p><div class="ctas" style="justify-content:center"><a class="btn" href="serve.html">Serve with us</a></div></div></section>'''
    page("community.html", "Community pastoring", community)

    # LEARN
    learn = hero("Christian education", "Grow in God's Word", "Training and resources to help you know the Bible and live it out.", "prayer.jpg") + f'''
<section class="block"><div class="wrap split">
  <div><div class="kicker">St Peter's Hall</div><h2>Training for the whole Diocese</h2><p class="body">St Peter's Hall is the home of training for the Anglican Diocese of Singapore, equipping current and future leaders, upholding our Anglican identity and building community among trainees.</p></div>
  <div class="fact">{icon("church")}<h3>Diocesan Certificate of Biblical Studies</h3><p>An 18-module programme that takes you through all 66 books of the Bible, to help you understand each book and apply it to your life.</p></div>
</div></section>
<section class="block tint"><div class="wrap center"><h2>Bible reading and reflection</h2><p class="sub">A two-year monthly plan for Bible study and reflection. Resources {TBC}</p></div></section>'''
    page("learn.html", "Christian education", learn)

    # EVENTS
    events = hero("Events", "What's coming up", "Join us at our upcoming gatherings and celebrations.", "kidsevent.jpg") + f'''
<section class="block"><div class="wrap"><div class="events">
  <div class="ev"><div class="date"><b>{TBC}</b></div><div><h3>Christmas services</h3><p>Celebrate the birth of Jesus with us. Dates and times to confirm.</p></div><a class="btn ghost" href="plan-a-visit.html">Plan a visit</a></div>
  <div class="ev"><div class="date"><b>1st &amp; 3rd weekend</b></div><div><h3>Holy Communion</h3><p>At our Saturday and Sunday services, every 1st and 3rd weekend of the month.</p></div><a class="btn ghost" href="services.html">Services</a></div>
  <div class="ev"><div class="date"><b>Weekly</b></div><div><h3>Pre-service prayer</h3><p>Saturdays from 4:10pm and Sundays from 9:30am.</p></div><a class="btn ghost" href="serve.html#prayer">Prayer ministry</a></div>
</div><p class="note">The church team can add and update events here easily from a phone.</p></div></section>'''
    page("events.html", "Events", events, "events.html")

    # GIVE
    give = hero("Give", "Partner with us in God's work", "Thank you for giving. Every gift helps us love God, love each other and be good neighbours.", "hall.jpg") + f'''
<section class="block"><div class="wrap grid3">
  <div class="fact">{icon("phone")}<h3>PayNow</h3><p>Scan our PayNow QR code. Details {TBC}</p></div>
  <div class="fact">{icon("mail")}<h3>Bank transfer</h3><p>Account details {TBC}</p></div>
  <div class="fact">{icon("church")}<h3>In person</h3><p>Give during our weekend services at St Andrew's Village.</p></div>
</div></section>
<section class="block tint"><div class="wrap center"><p class="verse">"Each of you should give what you have decided in your heart to give, not reluctantly or under compulsion, for God loves a cheerful giver."</p><p class="sub">2 Corinthians 9:7 (NIV)</p></div></section>'''
    page("give.html", "Give", give, "give.html")

    # CHINESE
    zh = hero("中文部", "欢迎来到复活堂", "Chinese Department, led by Rev Lee Kong Kheng", "seniors.jpg") + f'''
<section class="block"><div class="wrap split">
  <div class="roundpic"><img src="img/seniors.jpg" alt=""></div>
  <div><h2>欢迎你</h2><p class="body">复活堂中文部欢迎你来一同敬拜，认识主耶稣的爱。</p><p class="body">崇拜时间 {TBC}<br>地址：{ADDR}</p><div class="ctas"><a class="btn" href="contact.html">联络我们</a></div></div>
</div></section>''' + mapblock("地图 Map", tint=True)
    page("chinese.html", "中文部", zh)

    # CONTACT
    contact = hero("Contact", "We're here for you", "Questions, feedback, or want to get connected? Get in touch.", "welcome.jpg") + f'''
<section class="block"><div class="wrap split">
  <div class="facts one">
    <div class="fact">{icon("phone")}<h3>Call or WhatsApp</h3><p>6289 7611</p></div>
    <div class="fact">{icon("mail")}<h3>Email</h3><p>cor@cor.org.sg</p></div>
    <div class="fact">{icon("pin")}<h3>Visit</h3><p>{ADDR}</p></div>
  </div>
  {form('<label>Have you visited COR before?<select><option>Yes, I have attended a service</option><option>No, but I would like to visit and get connected</option><option>No, I am still exploring</option></select></label><label>Your name<input required></label><label>Email or phone<input required></label><label>Message<textarea rows="5" required></textarea></label>', "Send", "Thank you! We'll be in touch soon.")}
</div></section>''' + mapblock("Find us", tint=True)
    page("contact.html", "Contact", contact)
    base.finish_site(OUT, COR_CFG, page)


CSS = base.CSS
CSS = CSS.replace(
    ':root{--green:#1e3f23;--green2:#2b4731;--leaf:#22752f;--mist:#eef2ee;--ink:#1a1b1f;--mute:#5d6c64;--line:#e3e8e3;--paper:#fff;--font:"DM Sans",-apple-system,"Segoe UI",Roboto,sans-serif}',
    ':root{--green:#282828;--green2:#3a3532;--leaf:#c99a22;--mist:#f7f2e8;--ink:#282828;--mute:#6b6560;--line:#ebe4d6;--paper:#fff;--red:#d9273d;--font:"Raleway",-apple-system,"Segoe UI",Roboto,sans-serif;--serif:"Playfair Display",Georgia,serif}'
)
CSS += r"""
h1,h2,.cap h1,.pagehero h1,.scard .time,.big b,.verse{font-family:var(--serif);font-weight:600;letter-spacing:0}
.btn{background:var(--red)}
.btn.ghost{color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--ink);background:transparent}
.btn.white{background:#fff;color:var(--ink)}
.btn.glass{background:rgba(255,255,255,.18);color:#fff}
.mini{background:var(--red)}
.announce{background:linear-gradient(90deg,#f3e3b6,#dbc180);color:#43330b}
.live{background:var(--red)}
.logo{display:flex;align-items:center;gap:10px}
.logo img{height:42px}
.lname{font-family:var(--serif);font-weight:600;font-size:15px;line-height:1.1}
.right a.on{color:var(--red)}
.dgroup a .i{color:var(--leaf)}
.carousel,.pagehero{background:#282828}
.pagehero:after{background:linear-gradient(180deg,rgba(20,20,20,.25),rgba(20,20,20,.8))}
.pagehero .kicker{color:#f3d58a}
.block.green{background:#282828}
.kicker.light{color:#f3d58a}
.exp .i,.fact .i{color:var(--red)}
.steps span,.net b{background:var(--red)}
.cta{background:var(--red)}
.foot{background:#1f1d1b}
.flogo{background:transparent;padding:0;height:56px}
.threec{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin-top:36px}
.threec b{display:block;font-family:var(--serif);font-size:28px;color:#f3d58a}
.threec span{display:block;font-weight:700;color:#fff;margin-top:2px}
.threec p{color:rgba(255,255,255,.75);margin-top:4px}
.gcard{scroll-margin-top:90px}
.block[id]{scroll-margin-top:70px}
@media(max-width:960px){.lname{display:none}.threec{grid-template-columns:1fr}}
"""

COR_A11Y = ":focus-visible{outline-color:#c99a22}\n.skip{background:#282828}\n.kicker,.dlabel{color:#866717}\n.pagehero .kicker,.kicker.light{color:#f3d58a}\n.cta p{opacity:1}\n"

JS = base.JS.replace(base.JS[base.JS.index("const PAGES=["):base.JS.index("];", base.JS.index("const PAGES=["))+2], """const PAGES=[
 ['Plan a visit','plan-a-visit.html','first time new parking kids directions mrt bus potong pasir'],
 ['Services','services.html','saturday sunday 4:30pm 10am worship communion kingdom kidz'],
 ['Mustard Seed Service (youth)','services.html#youth','youth teens young people 13 26'],
 ['Kingdom Kidz','services.html#kids','children kids church family'],
 ['Watch online','watch.html','live stream sermon video youtube'],
 ['Cell groups','groups.html','cell group community'],
 ['Serve','serve.html','ministry volunteer music dance prayer missions media welcome children'],
 ['Community pastoring','community.html','neighbour community potong pasir help needy'],
 ['Christian education','learn.html','bible study dcbs st peters hall training'],
 ['Events','events.html','christmas events communion prayer'],
 ['Our story','about.html','history 1979 vision 3 cs communion common life commission team vicar'],
 ['中文部 Chinese Department','chinese.html','chinese mandarin 中文'],
 ['Give','give.html','give tithe offering paynow donate'],
 ['Contact us','contact.html','contact phone whatsapp email'],
];""")

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    build()
    print("built", sorted(p.name for p in OUT.glob("*.html")))
