"""Holy Trinity Church (Anglican), concept site in the Dan Martell-style layout used for FCBC.

Output: mockups/htc-dm/. Same ideas as the FCBC version: big group photo first, one coloured
phrase in the headline, a numbers row, photo cards grouped by who they are for, the vicar's
welcome as the story, a dark section, a sticky invite bar, short silent video loops, warm sand
background, and our own page behind every link.

Facts come only from holytrinitychurch.org.sg and the English bulletin of 20 December 2026.
Anything not found there shows a yellow [NEEDED: ...] tag. The vision statement is quoted exactly.
No online giving page, because Holy Trinity does not offer online giving.

Run: python3 build_htc_dm.py
"""
from pathlib import Path
import shutil
import subprocess

HERE = Path(__file__).parent
OUT = HERE / "mockups" / "htc-dm"
PHOTOS = HERE / "mockups" / "holy-trinity-church" / "img"
CLIPS = HERE / "sources" / "fcbc-clips"
NEEDED = []

ADDR = "1 Hamilton Road, Singapore 209175"
MAPQ = "Holy+Trinity+Church+1+Hamilton+Road+Singapore+209175"
MAP_EMBED = f"https://maps.google.com/maps?q={MAPQ}&z=16&output=embed"
MAP_LINK = f"https://www.google.com/maps/search/?api=1&query={MAPQ}"
DIR_LINK = f"https://www.google.com/maps/dir/?api=1&destination={MAPQ}"
YT = "https://www.youtube.com/@anglicanathtcsingapore1347"
IG = "https://www.instagram.com/holytrinitychurch.sg/"
FB = "https://www.facebook.com/holytrinitychurch.org.sg/"
WA = "https://wa.me/6590327656"
LIVE_ZH = "https://tinyurl.com/HTCLiveNow"
BULLETIN = "https://www.holytrinitychurch.org.sg/previous-bulletins"
TEL = '<a class="inline" href="tel:+6562965336">6296 5336</a>'
MAIL = '<a class="inline" href="mailto:admin@holytrinitychurch.org.sg">admin@holytrinitychurch.org.sg</a>'

NAV = [("visit.html", "Plan a visit"), ("watch.html", "Watch"), ("cell-groups.html", "Cell groups"),
       ("children.html", "Children"), ("youth.html", "NET Youth"), ("events.html", "Christmas"), ("about.html", "About"), ("chinese.html", "华文堂")]

ARROW = '<svg class="ar" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CAL = '<svg class="cal" viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M3.5 10h17M8 3v4M16 3v4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
_dims = {}


def need(t):
    NEEDED.append(t)
    return f'<span class="need">[NEEDED: {t}]</span>'


def img(name, alt="", cls="", extra=""):
    if name not in _dims:
        w, h = subprocess.run(["identify", "-format", "%w %h", str(OUT / "img" / name)], capture_output=True, text=True).stdout.split()
        _dims[name] = (w, h)
    w, h = _dims[name]
    c = f' class="{cls}"' if cls else ""
    return f'<img src="img/{name}" alt="{alt}" width="{w}" height="{h}"{c}{extra}>'


def vid(clip, cls="", button=False):
    v = (f'<video class="clip {cls}" autoplay muted loop playsinline preload="metadata" aria-hidden="true" '
         f'poster="vid/{clip}.jpg" width="1280" height="720"><source src="vid/{clip}.mp4" type="video/mp4"></video>')
    if button:
        v += '<button class="vpause" type="button" aria-label="Pause background video">&#10074;&#10074;</button>'
    return v


def ext(url, text, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a href="{url}"{c} rel="noopener">{text}</a>'


def btn(href, text, cls="btn green"):
    return ext(href, text, cls) if href.startswith("http") else f'<a class="{cls}" href="{href}">{text}</a>'


def card(cls, label, tag, title, text, link, pic):
    return f'''<article class="bcard {cls}">{pic}<div class="bshade"></div>
<p class="blabel">{label}</p>
<div class="bbody"><p class="btag">{tag}</p><h3>{title}</h3><p>{text}</p>{link}</div></article>'''


def phead(title, lead, media):
    return f'''<section class="phead"><div class="wrap phin"><div><h1>{title}</h1><p class="lead">{lead}</p></div>{media}</div></section>'''


def mapframe():
    return f'''<div class="mapwrap"><iframe class="map" title="Map to Holy Trinity Church, 1 Hamilton Road" src="{MAP_EMBED}" loading="eager" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<div class="acts">{ext(DIR_LINK, "Get directions", "btn green")}{ext(MAP_LINK, "Open in Google Maps", "tlink")}</div>'''


def page(fname, title, body, active="", desc=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == active else ""}>{t}</a>' for h, t in NAV[1:])
    menu = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Holy Trinity Church, Hamilton Road</title>
<meta name="description" content="{desc or 'Holy Trinity Church, an Anglican church at 1 Hamilton Road, Singapore. Sunday services at 9am and 11am in English and 9am in Chinese.'}">
<meta property="og:title" content="{title} | Holy Trinity Church"><meta property="og:image" content="og.jpg">
<link rel="icon" href="favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,700..900&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&display=swap">
<link rel="stylesheet" href="style.css"></head><body>
<a class="skip" href="#main">Skip to content</a>
<aside aria-label="Notices"><div class="concept">Concept redesign for Holy Trinity Church. Not the official website.</div>
<div class="notice"><b>Christmas Day, Friday 25 December, 10am:</b> one bilingual service for the whole parish. <a href="events.html">See Christmas at Holy Trinity</a></div></aside>
<header class="hdr"><div class="wrap hin">
  <a class="brand" href="index.html"><img src="img/logo.png" alt="Holy Trinity Church" width="800" height="379"></a>
  <nav class="dnav" aria-label="Main">{nav}</nav>
  <a class="btn green hcta" href="visit.html">Plan your visit</a>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu" aria-label="Open menu"><span></span><span></span></button>
</div></header>
<div id="menu" class="menu" hidden><nav aria-label="Menu">{menu}</nav>
  <p class="mfoot">{ADDR}<br>Sundays 9am and 11am English, 9am 华语</p></div>
<main id="main">{body}</main>
<footer class="ftr"><div class="wrap fgrid">
  <div><img class="flogo" src="img/logo-white.png" alt="Holy Trinity Church" width="800" height="379">
  <p>An Anglican church in the Diocese of Singapore. Sundays 9am and 11am in English, 9am in Chinese, at {ADDR}.</p>
  <p class="soc">{ext(IG, "Instagram")}{ext(FB, "Facebook")}{ext(YT, "YouTube")}{ext(WA, "WhatsApp")}</p></div>
  <div><p class="fh">Visit</p><a href="visit.html">Plan a visit</a><a href="visit.html#times">Service times</a><a href="watch.html">Watch online</a><a href="contact.html">Contact us</a></div>
  <div><p class="fh">Belong</p><a href="cell-groups.html">Cell groups</a><a href="children.html">Children</a><a href="youth.html">NET Youth</a><a href="chinese.html">华文堂</a></div>
  <div><p class="fh">Church office</p><p>{TEL}<br>Mon to Fri, 8.30am to 5pm<br>{MAIL}</p></div>
</div></footer>
<aside class="dock" aria-label="Plan your visit"><span class="dtext">Join us this Sunday: 9am or 11am in English, 9am in Chinese</span><a class="btn light" href="visit.html">Plan your visit</a></aside>
<script src="app.js"></script></body></html>'''
    (OUT / fname).write_text(html)


# ---------------------------------------------------------------- pages
def home():
    return f'''
<section class="hero">
  {img("youngadults.jpg", "Young adults from Holy Trinity Church smiling together outside the church", "hero-img", ' fetchpriority="high"')}
  <div class="hero-in">
    <p class="kick light">An Anglican church at 1 Hamilton Road</p>
    <h1>A spiritual home for <em>life's journey.</em></h1>
    <p class="hsub">Come as you are. Worship with us this Sunday in English or Mandarin, and find people who will walk with you.</p>
    <div class="hacts">{btn("visit.html", "Plan your visit")}<span class="when">{CAL}Sun 9am and 11am English<i></i>9am 华语</span></div>
  </div>
  <div class="hstats wrap">
    <div><b>3</b><span>services every Sunday,<br>9am and 11am</span></div>
    <div><b>2</b><span>languages,<br>English and 华语</span></div>
    <div><b>5</b><span>cell group times<br>every week</span></div>
    <div><b>4</b><span>new believers baptised<br>on 20 December</span></div>
  </div>
</section>

<section class="sec" id="for-you"><div class="wrap">
  <div class="shead"><div><p class="kick">For every age</p><h2>There's a place for you here.</h2></div>
  <p>Come on Sunday. Bring the kids. Join a cell group in the week. Pick where you would like to start.</p></div>
  <div class="bento">
    {card("wide solo", "Sunday services", "First time here / English and Chinese", "Find your seat this Sunday.",
          "English services at 9am and 11am. Chinese service at 9am. A creche room is ready for parents with infants and toddlers.",
          btn("visit.html", "Plan your visit"), vid("worship"))}
    {card("", "Children", "Parents / Sunday School", "Kids learn God's Word.",
          "Chinese Sunday School at 9am, English Sunday School at 11am, while you worship.",
          btn("children.html", "See Sunday School", "btn line-w"), img("kids.jpg", "Children in green shirts cheering at a church event"))}
    {card("", "NET Youth", "Teens and young people", "Nurture. Empower. Transform.",
          "A place for young people to surrender all to God and let Jesus lead.",
          btn("youth.html", "Meet NET Youth", "btn line-w"), img("youth.jpg", "NET Youth members gathered in a room, smiling for a group photo"))}
    {card("wide", "Cell groups", "Midweek / every age", "Life is better in small groups.",
          "Wednesday afternoons, Friday nights, Saturday 4pm and the 2nd Sunday at 1.30pm.",
          btn("cell-groups.html", "Find a cell group", "btn line-w"), vid("prayer"))}
  </div>
</div></section>

<section class="sec tint story"><div class="wrap split2">
  {img("vicar.jpg", "Revd Adrian Chong, Vicar of Holy Trinity Church", "simg tall")}
  <div><p class="kick">A word from our vicar</p><h2>You're welcome here.</h2>
  <p class="body">"Welcome to Holy Trinity Church. This is the spiritual home of a group of Christ followers who will support each other throughout life's journey. A listening ear and prayer are what we can offer to be connected to you. We welcome you to join us in seeking healing, freedom, joy, and to know Christ."</p>
  <p class="sig">Revd Adrian Chong, Vicar</p>
  <div class="vision"><p class="kick">Our vision</p><p>To be a caring community of believers in Jesus Christ, our Lord and Saviour. We seek to fulfil the Great Commission in the power of the Holy Spirit.</p></div>
  <div class="acts">{btn("about.html", "Meet our team")}{btn("chinese.html", "华文堂 Chinese congregation", "tlink")}</div></div>
</div></section>

<section class="sec feature"><div class="wrap split2">
  <div><p class="kick">This Christmas at Holy Trinity</p><h2>Jesus: the perfect and irresistible gift.</h2>
  <p class="body">Friday 25 December, 10am. One bilingual Christmas service for the whole parish, in the Upper and Lower Sanctuary. Children have their own Christmas Wonderfest at the same time.</p>
  <p class="body"><b>Bringing a friend?</b> The front rows are kept for guests and the people who invite them.</p>
  <div class="acts">{btn("events.html", "See Christmas services")}{btn("visit.html", "Plan your visit", "btn line")}</div>
  <div class="mini"><div><p class="kick">Sunday 27 December, after service</p><b>Celebrate Together 2026</b><span class="msub">Bring a snack to share. Share a laugh. End the year together as the family of God.</span></div></div></div>
  {img("fellowship.jpg", "Church members and children at a Holy Trinity family event with balloons", "fimg")}
</div></section>

<section class="dark2"><div class="wrap">
  <p class="kick light">Celebrating this Sunday</p>
  <h2>Four new believers. <em>One new chapter.</em></h2>
  <div class="split2 dk">
    {img("net.jpg", "Young people from NET Youth together after a meeting", "simg")}
    <div><p class="dlead">On 20 December, four people took the step of faith and were baptised at our 11am service. We are praying for them as they begin this new chapter with Christ.</p>
    <ol class="nlist">
      <li><span>01</span><div><h3>Come on Sunday.</h3><p>Worship and hear God's Word, in English at 9am or 11am, or in Chinese at 9am.</p></div></li>
      <li><span>02</span><div><h3>Join a cell group.</h3><p>Learn more about your faith and build friendships in a smaller group.</p></div></li>
      <li><span>03</span><div><h3>Take the baptism course.</h3><p>When you are ready to take the step of faith, we will walk with you.</p></div></li>
    </ol>
    <div class="acts">{btn("cell-groups.html", "Find a cell group", "btn light")}{btn("contact.html", "Ask about baptism", "tlink light")}</div></div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="shead"><div><p class="kick">Sermons</p><h2>Listen before you visit.</h2></div>
  <p>Our English services stream live on YouTube every Sunday at 9am and 11am.</p></div>
  <div class="sgrid">
    <div class="sitem"><p class="kick">This Sunday, Advent 4</p><h3>The Calling Still, "Follow Me"</h3><p>Romans 16:25-27<br>Revd Adrian Chong</p></div>
    <div class="sitem"><p class="kick">Next Sunday, after Christmas</p><h3>When the Carols Fade</h3><p>John 21:19b-25<br>Ps Geraldine Lau</p></div>
    <div class="sitem dark"><p class="kick light">Watch live</p><h3>Sundays, 9am and 11am</h3><p>English services on YouTube. Chinese service live at 9am.</p>{btn("watch.html", "How to watch", "btn light")}</div>
  </div>
</div></section>

<section class="sec tint"><div class="wrap signup">
  <div><p class="kick">Stay in the loop</p><h2>Get the weekly bulletin on WhatsApp.</h2>
  <p class="body">Service times, sermon readings and church news, every week. Join our WhatsApp broadcast at 9032 7656.</p></div>
  <div class="acts">{ext(WA, "Message us on WhatsApp", "btn green")}{ext(BULLETIN, "Read past bulletins", "tlink")}</div>
</div></section>'''


def visit():
    return phead("Plan your first Sunday at Holy Trinity", "Everything you need to know before you come, on one page.", vid("mrt", "phimg")) + f'''
<section class="sec" id="times"><div class="wrap"><h2 class="sr">At a glance</h2>
  <div class="facts">
    <div class="fact"><p class="kick">When</p><h3>Every Sunday</h3><p>English: 9am and 11am<br>Chinese: 9am</p></div>
    <div class="fact"><p class="kick">Where</p><h3>1 Hamilton Road</h3><p>Singapore 209175</p></div>
    <div class="fact"><p class="kick">By MRT</p><h3>Lavender or Bendemeer</h3><p>The two nearest stations.</p></div>
    <div class="fact"><p class="kick">By car</p><h3>Street parking</h3><p>Public parking along Hamilton Road, Tyrwhitt Road and Horne Road.</p></div>
  </div>
</div></section>
<section class="sec tint"><div class="wrap narrow">
  <h2>What to expect.</h2>
  <ol class="hsteps">
    <li><b>Choose your service.</b> 9am or 11am in English, or 9am in Chinese. All on Sunday at 1 Hamilton Road.</li>
    <li><b>Bring the kids.</b> Chinese Sunday School is at 9am and English Sunday School at 11am. A creche room is available for infants and toddlers.</li>
    <li><b>Worship with us.</b> We sing, pray and hear God's Word together. {need("how long a service usually takes")}</li>
    <li><b>Stay and connect.</b> Ask us about a cell group for your stage of life.</li>
  </ol>
  <p class="body">{need("dress code, and whether someone meets first-time guests at the door")}</p>
</div></section>
<section class="sec"><div class="wrap">
  <h2>Getting here.</h2><p class="body">{ADDR}. Nearest MRT: Lavender and Bendemeer.</p>
  {mapframe()}
</div></section>
<section class="sec tint"><div class="wrap narrow"><h2>Questions before you come?</h2>
  <p class="body">Call the church office at {TEL} (Mon to Fri, 8.30am to 5pm) or email {MAIL}.</p>
  <div class="acts">{btn("contact.html", "Contact us")}{btn("watch.html", "Watch a service first", "tlink")}</div></div></section>'''


def cell():
    times = [("Wednesday", "Afternoons"), ("Friday", "7.30pm"), ("Friday", "8pm"), ("Saturday", "4pm"), ("2nd Sunday of the month", "1.30pm")]
    return phead("Life is better together", "Find a cell group: a few people who pray, read the Bible and care for each other through the week.", vid("prayer", "phimg")) + f'''
<section class="sec"><div class="wrap split2">
  <div><p class="kick">Why cell groups</p><h2>Church is more than Sunday.</h2>
  <p class="body">According to the description given to the early church in Acts chapter 2, Christians gathered in worship not only as a big group in the temple courts but also in their homes as smaller groups.</p>
  <p class="body">So we gather together not only in church on Sunday but also during the week, in smaller groups that we call cell groups.</p></div>
  {img("fellowship.jpg", "Holy Trinity members sharing a meal and laughing together", "simg")}
</div></section>
<section class="sec tint"><div class="wrap">
  <h2>When cell groups meet.</h2>
  <div class="tgrid">{"".join(f'<div><b>{d}</b><span>{t}</span></div>' for d, t in times)}</div>
  <p class="body">{need("which groups are for seniors, working adults and young adults, and where each meets")}</p>
</div></section>
<section class="sec"><div class="wrap narrow">
  <h2>How to join.</h2>
  <ol class="hsteps">
    <li><b>Tell us about you.</b> Message our WhatsApp line or email the church office.</li>
    <li><b>Get matched.</b> We will suggest a group that suits your stage of life and schedule.</li>
    <li><b>Go to your first meeting.</b> Whether you are new or have been around for a while, our cell groups would love to meet you.</li>
  </ol>
  <div class="acts">{ext(WA, "Ask on WhatsApp", "btn green")}<a class="tlink" href="mailto:admin@holytrinitychurch.org.sg">Email the church office</a></div>
</div></section>'''


def children():
    return phead("Children's Ministry", "Every Sunday, kids learn God's Word while you worship.", img("kids.jpg", "", "phimg", ' fetchpriority="high"')) + f'''
<section class="sec"><div class="wrap split2">
  <div><p class="kick">What we believe</p><h2>The Bible is the source of every lesson.</h2>
  <p class="body">The Children's Ministry is committed to teaching and training children in the Word of God, because Scripture is "God-breathed and inspired and is useful for teaching, rebuking, correcting and training in righteousness."</p>
  <p class="cite">2 Timothy 3:16</p></div>
  {vid("kids", "simg")}
</div></section>
<section class="sec tint"><div class="wrap">
  <h2>Sunday School times.</h2>
  <div class="facts three">
    <div class="fact"><p class="kick">Chinese</p><h3>Sundays, 9am</h3><p>During the 9am Chinese service.</p></div>
    <div class="fact"><p class="kick">English</p><h3>Sundays, 11am</h3><p>During the 11am English service.</p></div>
    <div class="fact"><p class="kick">Little ones</p><h3>Creche room</h3><p>For parents with infants and toddlers.</p></div>
  </div>
  <p class="body">{need("age groups for each class, and how to check children in")}</p>
  <div class="acts">{btn("visit.html", "Plan your visit")}{btn("events.html", "Children's Christmas Wonderfest", "tlink")}</div>
</div></section>'''


def youth():
    net = [("N", "Nurture", "The ministry aims to be like the shore in Luke 5:11, where our young people can 'park' their lives, surrender all that they are to God and allow Jesus to lead as they follow Him."),
           ("E", "Empower", "Not with earthly power or authority, but with the empowerment God has given to all His children, so they live a victorious life in Christ and in the power of the Holy Spirit."),
           ("T", "Transform", "A change in identity and purpose, just like the fishermen who became fishers of men, and whose purpose changed from making a living to God's great commission.")]
    return phead("NET Youth", "Nurture. Empower. Transform. A place for young people to follow Jesus together.", img("net.jpg", "", "phimg", ' fetchpriority="high"')) + f'''
<section class="sec"><div class="wrap">
  <h2>What NET stands for.</h2>
  <ol class="nlist light">{"".join(f'<li><span>{l}</span><div><h3>{w}.</h3><p>{t}</p></div></li>' for l, w, t in net)}</ol>
</div></section>
<section class="sec tint"><div class="wrap split2">
  {img("youth.jpg", "NET Youth members together after a meeting", "simg")}
  <div><p class="kick">This December</p><h2>Youth Service and Youth Camp.</h2>
  <p class="body">NET Youth led the 9am Youth Service on Sunday 20 December with Ps James Chan, and the NET Ministry Youth Camp ran from 20 to 23 December 2026.</p>
  <p class="body">{need("when NET Youth meets each week, and the ages it is for")}</p>
  <div class="acts">{ext(IG, "Follow us on Instagram", "btn green")}{btn("contact.html", "Ask about NET Youth", "tlink")}</div></div>
</div></section>'''


def events():
    rows = [("Sun 20 Dec", "9am, Lower Sanctuary", "Youth Service", "Ps James Chan"),
            ("Sun 20 Dec", "11am, Upper Sanctuary", "Contemporary Service and Baptism", "Revd Adrian Chong"),
            ("Sun 20 Dec", "4pm, Upper Sanctuary", "The Nine Lessons and Carols", "Dr Margaret Chen"),
            ("Fri 25 Dec", "10am, Upper and Lower Sanctuary", "Parish Combined Christmas Seekers' Service (bilingual)", "With the Children's Christmas Wonderfest in Joy Rooms 1 and 2"),
            ("Sun 27 Dec", "After service", "Celebrate Together 2026", "Bring a snack to share"),
            ("Sat 23 Jan 2027", "10am onwards", "Church-wide Spring-Cleaning Day", "Young or old, all you need is a willing heart")]
    return phead("Christmas at Holy Trinity", "Jesus: the perfect and irresistible gift. Come and celebrate with us, and bring someone with you.", img("fellowship.jpg", "", "phimg", ' fetchpriority="high"')) + f'''
<section class="sec"><div class="wrap">
  <div class="xmas"><p class="kick">Christmas Day</p><h2>Friday 25 December, 10am.</h2>
  <p class="body">One bilingual service for the whole parish, in the Upper and Lower Sanctuary, from 10am to 11.30am. Children have their own Christmas Wonderfest in Joy Rooms 1 and 2 at the same time.</p>
  <p class="body">The front rows are kept for guests and the people who invite them.</p>
  <div class="acts">{btn("visit.html", "Plan your visit")}</div></div>
</div></section>
<section class="sec tint"><div class="wrap">
  <h2>What's on.</h2>
  <ul class="elist">{"".join(f'<li><b class="ed">{d}</b><div><h3>{t}</h3><p>{w}. {n}.</p></div></li>' for d, w, t, n in rows)}</ul>
  <p class="fine">From the church bulletin of 20 December 2026.</p>
</div></section>'''


def watch():
    return phead("Watch online", "Worship with us wherever you are. Our services stream live every Sunday.", vid("worship", "phimg")) + f'''
<section class="sec"><div class="wrap"><h2 class="sr">How to watch</h2>
  <div class="facts three">
    <div class="fact"><p class="kick">English</p><h3>Sundays, 9am and 11am</h3><p>Live on our YouTube channel.</p>{ext(YT, "Open YouTube", "tlink")}</div>
    <div class="fact"><p class="kick">华语 Chinese</p><h3>Sundays, 9am</h3><p>Live link for the Chinese service.</p>{ext(LIVE_ZH, "Watch the Chinese service", "tlink")}</div>
    <div class="fact"><p class="kick">Bulletin</p><h3>Readings and notices</h3><p>The weekly bulletin, in English and Chinese.</p>{ext(BULLETIN, "Past bulletins", "tlink")}</div>
  </div>
</div></section>
<section class="sec tint"><div class="wrap">
  <h2>Sermon series.</h2>
  <div class="sgrid">
    <div class="sitem"><p class="kick">20 December, Advent 4</p><h3>The Calling Still, "Follow Me"</h3><p>Romans 16:25-27. Revd Adrian Chong.</p></div>
    <div class="sitem"><p class="kick">27 December, after Christmas</p><h3>When the Carols Fade</h3><p>John 21:19b-25. Ps Geraldine Lau.</p></div>
    <div class="sitem"><p class="kick">Past sermons</p><h3>{need("latest sermon videos")}</h3><p>Every service is on our YouTube channel.</p>{ext(YT, "See all videos", "tlink")}</div>
  </div>
</div></section>'''


def about():
    staff = [("Revd Adrian Chong", "Vicar"), ("Ps James Chan", "Pastor"), ("Ps Geraldine Lau", "Pastor"), ("Ps Zhu Xiaoyun", "Pastor"), ("Ps Zhang Xiaohong", "Pastor"),
             ("Owen Lum", "Brother"), ("林爱铨", "同工"), ("夏日燕", "干事"), ("Betty Tan", "Admin"), ("Jeremy Yip", "Facilities"), ("Phua Eng Ann", "Verger")]
    return phead("About Holy Trinity", "A caring community of believers, at 1 Hamilton Road. Part of the Anglican Diocese of Singapore.", img("youngadults.jpg", "", "phimg", ' fetchpriority="high"')) + f'''
<section class="sec"><div class="wrap split2">
  {img("vicar.jpg", "Revd Adrian Chong", "simg tall")}
  <div><p class="kick">Vicar's welcome</p><h2>You're welcome here.</h2>
  <p class="body">"Welcome to Holy Trinity Church. This is the spiritual home of a group of Christ followers who will support each other throughout life's journey. A listening ear and prayer are what we can offer to be connected to you. We welcome you to join us in seeking healing, freedom, joy, and to know Christ."</p>
  <p class="body zh" lang="zh">欢迎来到圣三一堂。这是一群彼此扶持，同走属灵天路的基督追随者属灵的家。我们会籍着聆听和祷告与你们联系。我们欢迎你们一同来寻求医治、自由、喜乐，并认识耶稣基督。</p>
  <p class="sig">Revd Adrian Chong Kum Cheong 锺锦祥牧师</p></div>
</div></section>
<section class="dark2"><div class="wrap narrow"><p class="kick light">Vision and mission</p>
  <h2>To be a caring community of believers in Jesus Christ, <em>our Lord and Saviour.</em></h2>
  <p class="dlead">We seek to fulfil the Great Commission in the power of the Holy Spirit.</p></div></section>
<section class="sec" id="team"><div class="wrap">
  <h2>Our team.</h2>
  <div class="team">{"".join(f'<div><b>{n}</b><span>{r}</span></div>' for n, r in staff)}</div>
  <p class="body">Diocesan Bishop of Singapore: The Most Revd Dr Titus Chung. Archdeacon of Singapore: Ven Daniel Wee Chun Chian.</p>
  <p class="body">{need("staff photos, and a short history of Holy Trinity Church")}</p>
</div></section>'''


def chinese():
    return phead("华文堂", "欢迎来到圣三一堂。华文崇拜：每周日早上9点。", img("fellowship.jpg", "", "phimg", ' fetchpriority="high"')) + f'''
<section class="sec" lang="zh"><div class="wrap split2">
  <div><p class="kick">欢迎你</p><h2>彼此扶持，同走天路。</h2>
  <p class="body">欢迎来到圣三一堂。这是一群彼此扶持，同走属灵天路的基督追随者属灵的家。我们会籍着聆听和祷告与你们联系。我们欢迎你们一同来寻求医治、自由、喜乐，并认识耶稣基督。</p>
  <p class="sig">锺锦祥牧师</p></div>
  <div class="facts one">
    <div class="fact"><p class="kick">崇拜</p><h3>每周日早上9点</h3><p>华文崇拜，同步网上直播。</p>{ext(LIVE_ZH, "观看直播", "tlink")}</div>
    <div class="fact"><p class="kick">儿童</p><h3>主日学：早上9点</h3><p>华文儿童主日学，设有婴幼儿室。</p></div>
    <div class="fact"><p class="kick">地址</p><h3>1 Hamilton Road</h3><p>Singapore 209175。最近地铁站：Lavender、Bendemeer。</p></div>
  </div>
</div></section>
<section class="sec tint"><div class="wrap narrow"><h2 lang="zh">联络我们</h2>
  <p class="body" lang="zh">电话 {TEL}（星期一至五，早上8点30分至下午5点），电邮 {MAIL}。</p>
  <div class="acts">{btn("visit.html", "Plan a visit (English)")}{btn("contact.html", "联络我们", "tlink")}</div></div></section>'''


def contact():
    closed = ["24 Dec (Thu): afternoon only", "29 Dec (Tue): closed, off-in-lieu for Christmas Day", "31 Dec (Thu): afternoon only", "1 Jan 2027 (Fri): closed, New Year's Day"]
    return phead("Contact us", "Ask a question, share your testimony, or send us a prayer request.", img("building.jpg", "", "phimg", ' fetchpriority="high"')) + f'''
<section class="sec"><div class="wrap"><h2 class="sr">Ways to reach us</h2>
  <div class="facts">
    <div class="fact"><p class="kick">Call</p><h3>{TEL}</h3><p>Mon to Fri, 8.30am to 5pm</p></div>
    <div class="fact"><p class="kick">Email</p><h3 class="sm">{MAIL}</h3><p>For questions, testimonies and prayer requests.</p></div>
    <div class="fact"><p class="kick">WhatsApp</p><h3>{ext(WA, "9032 7656", "inline")}</h3><p>Our weekly broadcast line.</p></div>
    <div class="fact"><p class="kick">Visit</p><h3>1 Hamilton Road</h3><p>Singapore 209175</p></div>
  </div>
  <div class="alert"><b>Office closures this season.</b> {"; ".join(closed)}. For urgent help during these times, contact the pastoral staff directly.</div>
</div></section>
<section class="sec tint"><div class="wrap">{mapframe()}</div></section>'''


def notfound():
    return phead("This page isn't here", "But you're welcome at Holy Trinity this Sunday.", img("youngadults.jpg", "", "phimg")) + f'''
<section class="sec"><div class="wrap narrow"><div class="acts">{btn("index.html", "Go to the home page")}{btn("visit.html", "Plan your visit", "tlink")}</div></div></section>'''


CSS = r"""
:root{--green:#1e3f23;--green-2:#2b5a32;--leaf:#2f6b37;--ink:#14170f;--text:#2c302a;--mute:#5a5f55;--paper:#F6EEE3;--cream:#ECDFCF;--soft:#fffdf9;--line:#ddd0bd;
--head:"Archivo",Impact,sans-serif;--body:"DM Sans",-apple-system,"Segoe UI",Roboto,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{font:17px/1.6 var(--body);color:var(--text);background:var(--paper);padding-bottom:64px}
img,video{display:block;max-width:100%;height:auto}
a{color:inherit}
.wrap{max-width:1200px;margin:0 auto;padding:0 24px}
.narrow{max-width:820px}
h1,h2{font-family:var(--head);font-stretch:62%;font-variation-settings:"wdth" 62;font-weight:900;text-transform:uppercase;line-height:.95;letter-spacing:-.01em;color:var(--ink)}
h2{font-size:clamp(40px,5vw,68px)}
h2 em,h1 em{font-style:normal;color:var(--leaf)}
h3{font-size:21px;line-height:1.25;color:var(--ink)}
.kick{font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--leaf);margin-bottom:12px}
.kick.light{color:#cfe3c7}
.body{margin-top:16px;max-width:38em}
.fine,.cite{font-size:14px;color:var(--mute);margin-top:14px}
.sig{margin-top:18px;font-weight:700;color:var(--green)}
.zh{color:var(--mute)}
.need{display:inline-block;background:#fff1a8;color:#4b3b00;border:1px solid #e3c94d;font:600 13px/1.4 ui-monospace,Menlo,monospace;padding:4px 8px;border-radius:4px}
.skip{position:absolute;left:-999px;top:8px;background:#fff;color:var(--ink);padding:10px 16px;z-index:100;font-weight:700}
.skip:focus{left:8px}
:focus-visible{outline:3px solid #c98a12;outline-offset:2px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:12px 24px;border-radius:999px;font:700 16px var(--body);text-decoration:none;white-space:nowrap;border:0;cursor:pointer;transition:transform .15s,background .15s}
.btn:hover{transform:translateY(-1px)}
.btn.green{background:var(--green);color:#fff}.btn.green:hover{background:var(--green-2)}
.btn.light{background:#fff;color:var(--green)}
.btn.line{box-shadow:inset 0 0 0 2px var(--green);color:var(--green)}
.btn.line-w{box-shadow:inset 0 0 0 2px #fff;color:#fff}
.tlink{display:inline-flex;align-items:center;min-height:44px;font-weight:700;color:var(--green);text-decoration:underline;text-underline-offset:4px}
.tlink.light{color:#fff}
.inline{color:var(--green);font-weight:700;text-underline-offset:3px;word-break:break-word;display:inline-block;padding:12px 0;margin:-12px 0}
.acts{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;margin-top:26px}
.concept{background:#111;color:#ddd;font-size:12px;text-align:center;padding:5px 12px}
.notice{background:var(--cream);font-size:15px;text-align:center;padding:9px 16px}
.notice a{color:var(--green);font-weight:700;display:inline-block;padding:12px 0;margin:-12px 0}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.hdr{position:sticky;top:0;z-index:50;background:var(--paper);border-bottom:1px solid var(--line)}
.hin{display:flex;align-items:center;gap:24px;min-height:72px}
.brand{display:flex;align-items:center;min-height:44px}
.brand img{height:46px;width:auto}
.dnav{display:flex;gap:20px;margin-left:auto;font-weight:500;font-size:15px}
.dnav a{text-decoration:none;padding:10px 0}
.dnav a:hover,.dnav a[aria-current]{color:var(--leaf);text-decoration:underline;text-underline-offset:6px}
.hcta{min-height:44px;padding:10px 20px;font-size:15px}
.menu-btn{display:none;margin-left:auto;width:48px;height:48px;border-radius:50%;border:1px solid var(--line);background:var(--paper);cursor:pointer;flex-direction:column;align-items:center;justify-content:center;gap:6px}
.menu-btn span{display:block;width:20px;height:2px;background:var(--ink);transition:transform .2s}
.menu-btn[aria-expanded=true] span:first-child{transform:translateY(4px) rotate(45deg)}
.menu-btn[aria-expanded=true] span:last-child{transform:translateY(-4px) rotate(-45deg)}
.menu{position:fixed;inset:0;z-index:40;background:var(--paper);padding:140px 24px 32px;overflow:auto}
.menu nav{display:flex;flex-direction:column}
.menu nav a{font:900 34px/1.15 var(--head);font-stretch:62%;font-variation-settings:"wdth" 62;text-transform:uppercase;text-decoration:none;color:var(--ink);padding:8px 0;border-bottom:1px solid var(--line)}
.mfoot{margin-top:24px;color:var(--mute);font-size:15px}
/* hero */
.hero{background:#0f1a10;text-align:center;position:relative}
.hero-img{width:100%;height:clamp(360px,50vw,660px);object-fit:cover;object-position:50% 40%;-webkit-mask-image:linear-gradient(180deg,#000 72%,transparent 100%);mask-image:linear-gradient(180deg,#000 72%,transparent 100%)}
.hero-in{position:relative;z-index:2;margin-top:clamp(-120px,-7vw,-40px);padding:0 22px 44px}
.hero h1{color:#fff;font-size:clamp(52px,7.4vw,112px);max-width:16ch;margin:0 auto}
.hero h1 em{color:#9fd08f}
.hsub{color:#e5ecdf;max-width:36em;margin:18px auto 0;font-size:clamp(17px,1.5vw,20px)}
.hacts{display:flex;flex-wrap:wrap;gap:14px 22px;justify-content:center;align-items:center;margin-top:28px}
.hero .btn.green{background:#fff;color:var(--green)}
.when{display:inline-flex;align-items:center;gap:8px;color:#fff;font-weight:600;font-size:15px}
.when i{width:1px;height:16px;background:rgba(255,255,255,.4)}
.cal{width:18px;height:18px}
.hstats{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;border-top:1px solid rgba(255,255,255,.14);padding-top:22px;padding-bottom:24px}
.hstats div{display:flex;align-items:center;gap:12px;justify-content:center;text-align:left;min-width:0}
.hstats b{font:900 44px/1 var(--head);font-stretch:62%;font-variation-settings:"wdth" 62;color:#fff}
.hstats span{color:#c9d4c3;font-size:13px;line-height:1.35}
/* sections */
.sec{padding:96px 0}
.tint{background:var(--cream)}
.shead{display:grid;grid-template-columns:1.2fr 1fr;gap:40px;align-items:end;margin-bottom:40px}
.shead>p{color:var(--mute);max-width:30em}
.bento{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.bcard{position:relative;min-height:440px;border-radius:14px;overflow:hidden;background:#111;color:#fff;display:flex;flex-direction:column;justify-content:space-between}
.bcard.wide{grid-column:span 2}
.bcard>img,.bcard>video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .5s}
.bcard:hover>img{transform:scale(1.03)}
.bshade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 30%,rgba(0,0,0,.25) 50%,rgba(0,0,0,.86) 100%)}
.blabel{position:relative;padding:22px 24px 0;font-weight:700;font-size:17px}
.bbody{position:relative;padding:24px;max-width:34em}
.btag{font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;margin-bottom:8px;color:#e6efe1}
.bbody h3{color:#fff;font-size:26px}
.bbody p{color:#eef2ea;margin-top:8px;font-size:15.5px}
.bbody .btn{margin-top:18px}
.bcard.solo>img,.bcard.solo>video{left:auto;width:60%}
.bcard.solo .bshade{background:linear-gradient(90deg,#111 40%,rgba(17,17,17,0) 62%)}
.bcard.solo .bbody{max-width:46%}
.bcard .btn.green{background:#fff;color:var(--green)}
.split2{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.simg{width:100%;border-radius:14px;aspect-ratio:4/3;object-fit:cover}
.simg.tall{aspect-ratio:4/5;object-position:50% 20%;max-height:640px}
.vision{margin-top:28px;background:var(--soft);border-left:4px solid var(--leaf);padding:18px 20px;border-radius:4px}
.vision p:last-child{font-weight:700;color:var(--ink)}
.feature{background:#e4ead9}
.fimg{width:100%;border-radius:14px;aspect-ratio:3/2;object-fit:cover;box-shadow:0 24px 48px -20px rgba(20,30,10,.45)}
.mini{margin-top:30px;border-top:1px solid #c4cfb5;padding-top:20px}
.mini b{display:block;font-size:18px;color:var(--ink)}
.msub{display:block;color:var(--mute);font-size:15px;margin-top:4px}
.dark2{background:#101a11;color:#e5ecdf;padding:96px 0}
.dark2 h2{color:#fff}.dark2 h2 em{color:#9fd08f}
.dk{margin-top:40px;align-items:start}
.dlead{font-size:19px;color:#fff;margin-top:6px}
.nlist{list-style:none;margin-top:18px}
.nlist li{display:grid;grid-template-columns:44px 1fr;gap:14px;padding:18px 0;border-top:1px solid rgba(255,255,255,.14)}
.nlist li>span{font:900 15px var(--head);color:#9fd08f;padding-top:3px}
.nlist h3{color:#fff;font-size:19px}
.nlist p{color:#c9d4c3;font-size:15.5px;margin-top:4px}
.nlist.light li{border-top-color:var(--line)}
.nlist.light li>span{color:var(--leaf);font-size:28px;padding-top:0}
.nlist.light h3{color:var(--ink)}.nlist.light p{color:var(--text)}
.sgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.sitem{background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:26px}
.sitem h3{font-size:22px}
.sitem p:not(.kick){color:var(--mute);margin-top:8px}
.sitem.dark{background:var(--green);border-color:var(--green)}
.sitem.dark h3{color:#fff}.sitem.dark p:not(.kick){color:#dde8d6}
.sitem .btn{margin-top:18px}
.signup{display:grid;grid-template-columns:1.3fr 1fr;gap:40px;align-items:center;background:var(--soft);border-radius:18px;padding:44px}
/* inner pages */
.phead{padding:64px 0 24px}
.phin{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center}
.phead h1{font-size:clamp(46px,6vw,84px)}
.lead{font-size:19px;color:var(--mute);margin-top:18px;max-width:30em}
.phimg{width:100%;aspect-ratio:16/11;object-fit:cover;border-radius:14px}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.facts.three{grid-template-columns:repeat(3,1fr)}
.facts.one{grid-template-columns:1fr}
.fact{background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:24px}
.fact h3{font-size:20px}.fact h3.sm{font-size:16px}
.fact p:not(.kick){color:var(--mute);margin-top:6px;font-size:15.5px}
.tint .facts{margin-top:30px}
.hsteps{list-style:none;counter-reset:s;margin-top:26px}
.hsteps li{counter-increment:s;position:relative;padding:16px 0 16px 56px;border-bottom:1px solid var(--line)}
.hsteps li:before{content:counter(s);position:absolute;left:0;top:14px;width:36px;height:36px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;font-weight:700}
.hsteps b{color:var(--ink)}
.tgrid{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-top:28px}
.tgrid div{background:var(--soft);border-radius:12px;padding:20px;border:1px solid var(--line)}
.tgrid b{display:block;color:var(--ink)}
.tgrid span{font:900 30px/1.1 var(--head);font-stretch:62%;font-variation-settings:"wdth" 62;color:var(--leaf)}
.mapwrap{margin-top:26px;border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#e7e0d4}
.map{width:100%;height:380px;border:0;display:block}
.xmas{background:var(--green);color:#e5ecdf;border-radius:18px;padding:48px}
.xmas h2{color:#fff}.xmas .kick{color:#cfe3c7}.xmas .body{color:#e5ecdf}
.xmas .btn.green{background:#fff;color:var(--green)}
.elist{list-style:none;margin-top:26px}
.elist li{display:grid;grid-template-columns:170px 1fr;gap:20px;padding:20px 0;border-top:1px solid var(--line)}
.ed{font:900 24px/1.1 var(--head);font-stretch:62%;font-variation-settings:"wdth" 62;text-transform:uppercase;color:var(--leaf)}
.elist p{color:var(--mute);margin-top:4px}
.team{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:28px}
.team div{background:var(--soft);border:1px solid var(--line);border-radius:12px;padding:16px}
.team b{display:block;color:var(--ink)}.team span{color:var(--mute);font-size:15px}
.alert{margin-top:28px;background:var(--soft);border-left:4px solid #c98a12;padding:16px 20px;border-radius:4px}
/* footer and dock */
.ftr{background:#101a11;color:#c9d4c3;padding:64px 0 40px;font-size:15px}
.fgrid{display:grid;grid-template-columns:1.6fr 1fr 1fr 1.2fr;gap:32px}
.flogo{height:56px;width:auto;margin-bottom:14px}
.ftr a{display:block;color:#fff;text-decoration:none;padding:6px 0}
.ftr p a{display:inline}
.fh{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#9fd08f;margin-bottom:8px}
.soc{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.ftr .soc a{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border:1px solid rgba(255,255,255,.3);border-radius:999px}
.ftr .inline{color:#fff}
.dock{position:fixed;left:0;right:0;bottom:0;z-index:30;display:flex;align-items:center;justify-content:center;gap:20px;background:var(--green);color:#fff;padding:10px 16px;font-weight:700;transition:transform .3s}
.dock.away{transform:translateY(110%)}
.dock .btn{min-height:44px;padding:8px 20px;white-space:nowrap;flex:none}
video.clip{background:#111}
.vpause{position:absolute;z-index:3;right:16px;top:16px;width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.5);background:rgba(0,0,0,.45);color:#fff;cursor:pointer}
@media(max-width:1080px){.dnav{display:none}.menu-btn{display:flex}.hcta{display:none}
 .bento{grid-template-columns:1fr 1fr}.bcard.wide{grid-column:span 2}
 .facts{grid-template-columns:1fr 1fr}.tgrid{grid-template-columns:repeat(3,1fr)}.team{grid-template-columns:repeat(3,1fr)}.fgrid{grid-template-columns:1fr 1fr}}
@media(max-width:760px){body{font-size:16px}.sec,.dark2{padding:64px 0}
 .brand img{height:40px}
 .hero-in{margin-top:-30px;padding-bottom:32px}.hero h1{font-size:52px}
 .hstats{grid-template-columns:1fr 1fr;row-gap:18px}.hstats div{justify-content:flex-start}.hstats b{font-size:36px}
 .shead,.split2,.phin,.signup{grid-template-columns:1fr;gap:28px}
 .bento{grid-template-columns:1fr}.bcard.wide{grid-column:auto}.bcard{min-height:460px}
 .bcard.solo{min-height:560px}.bcard.solo>img,.bcard.solo>video{width:100%;height:52%;inset:0 0 auto 0}
 .bcard.solo .bshade{background:linear-gradient(180deg,rgba(17,17,17,0) 38%,#111 54%)}.bcard.solo .bbody{max-width:none}
 .sgrid,.facts,.facts.three,.tgrid,.team,.fgrid{grid-template-columns:1fr}
 .signup,.xmas{padding:28px}
 .elist li{grid-template-columns:1fr;gap:6px}
 .dock{gap:12px;padding:10px 12px}.dock .dtext{font-size:13px;line-height:1.3}.dock .btn{font-size:13px;padding:8px 14px}}
@media(prefers-reduced-motion:reduce){*{transition:none !important;scroll-behavior:auto !important}}
"""

JS = r"""(function(){
var b=document.querySelector('.menu-btn'),m=document.getElementById('menu');
if(b&&m)b.addEventListener('click',function(){var o=m.hidden;if(o){var h=document.querySelector('.hdr').getBoundingClientRect().bottom;m.style.paddingTop=(h+20)+'px';}m.hidden=!o;b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu');document.body.style.overflow=o?'hidden':'';});
var d=document.querySelector('.dock'),f=document.querySelector('.ftr');
function dk(){if(!d||!f)return;d.classList.toggle('away',f.getBoundingClientRect().top<innerHeight);}
addEventListener('scroll',dk,{passive:true});dk();
var calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
[].forEach.call(document.querySelectorAll('video.clip'),function(v){if(calm){v.removeAttribute('autoplay');v.pause();return;}
 if('IntersectionObserver' in window)new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var p=v.play();if(p&&p.catch)p.catch(function(){});}else v.pause();});}).observe(v);});
})();"""


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "img").mkdir(parents=True)
    (OUT / "vid").mkdir()
    for f in PHOTOS.glob("*.jpg"):
        subprocess.run(["convert", str(f), "-resize", "1600x1600>", "-strip", "-quality", "78", "-interlace", "Plane", str(OUT / "img" / f.name)], check=True)
    shutil.copy(PHOTOS / "logo.png", OUT / "img" / "logo.png")
    subprocess.run(["convert", str(PHOTOS / "logo.png"), "-alpha", "on", "-fill", "white", "-colorize", "100", str(OUT / "img" / "logo-white.png")], check=True)
    subprocess.run(["convert", str(PHOTOS / "logo.png"), "-crop", "379x379+0+0", "-resize", "64x64", str(OUT / "favicon.png")], check=True)
    subprocess.run(["convert", str(PHOTOS / "youngadults.jpg"), "-resize", "1200x630^", "-gravity", "center", "-extent", "1200x630", "-quality", "75", str(OUT / "og.jpg")], check=True)
    for c in ("worship", "prayer", "kids", "mrt"):
        for ext_ in ("mp4", "jpg"):
            shutil.copy(CLIPS / f"{c}.{ext_}", OUT / "vid" / f"{c}.{ext_}")
    (OUT / "style.css").write_text(CSS)
    (OUT / "app.js").write_text(JS)
    page("index.html", "A spiritual home for life's journey", home())
    page("visit.html", "Plan your visit", visit(), "visit.html")
    page("cell-groups.html", "Cell groups", cell(), "cell-groups.html")
    page("children.html", "Children's Ministry", children(), "children.html")
    page("youth.html", "NET Youth", youth(), "youth.html")
    page("events.html", "Christmas at Holy Trinity", events(), "events.html")
    page("watch.html", "Watch online", watch(), "watch.html")
    page("about.html", "About us", about(), "about.html")
    page("chinese.html", "华文堂 Chinese congregation", chinese(), "chinese.html")
    page("contact.html", "Contact us", contact())
    page("404.html", "Page not found", notfound())
    base = "https://www.holytrinitychurch.org.sg/"
    names = sorted(f.name for f in OUT.glob("*.html") if f.name != "404.html")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{base}{'' if n == 'index.html' else n}</loc></url>\n" for n in names) + "</urlset>\n")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}sitemap.xml\n")
    return list(dict.fromkeys(NEEDED))


if __name__ == "__main__":
    print("NEEDED:", *build(), sep="\n - ")
