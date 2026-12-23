"""FCBC concept, version 4: Dan Martell-style categorising and layout.

Layout borrowed (structure only): photo hero with one coloured phrase and a stats row,
an audience-tagged bento of four cards, a story block with photo, a scrolling row of
real quotes with a headline result, a featured series, a dark "bless society" block
with a numbered list, recent sermons, a sign-up card and a sticky bottom bar.
All words are FCBC's facts in FCBC's voice. The mission is quoted exactly.

Run: python3 build_fcbc_dm.py   ->   mockups/fcbc-dm/
"""
from pathlib import Path
import build_fcbc_site as m

HERE = Path(__file__).parent
m.OUT = HERE / "mockups" / "fcbc-dm"
img, cta, ext, need, PLAY, ARROW = m.img, m.cta, m.ext, m.need, m.PLAY, m.ARROW
CAL = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M3.5 10h17M8 3v4M16 3v4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'


def btn(href, text, cls="btn red", external=False):
    return ext(href, text, cls) if external else f'<a class="{cls}" href="{href}">{text}</a>'


def card(cls, label, tag, title, text, link, pic):
    return f'''<article class="bcard {cls}">{pic}<div class="bshade"></div>
<p class="blabel">{label}</p>
<div class="bbody"><p class="btag">{tag}</p><h3>{title}</h3><p>{text}</p>{link}</div></article>'''


def quote(big, small, text, name, role):
    return f'''<figure class="q"><p class="qbig">{big}</p><p class="qsmall">{small}</p>
<blockquote>"{text}"</blockquote><figcaption><b>{name}</b><span>{role}</span></figcaption></figure>'''


HOME = f'''
<section class="hero">
  {img("ig-40th-family.jpg", "Hundreds of FCBC members together in the church hall for the 40th anniversary", "hero-img", ' fetchpriority="high"')}
  <div class="hero-in">
    <p class="kick light">Weekend services at Touch Centre, Marine Parade</p>
    <h1>A church home for <em>your whole family.</em></h1>
    <p class="hsub">Join the FCBC family this weekend, in English, Mandarin, Hokkien or at Youth.</p>
    <div class="hrow2">{cta("Plan your visit", "btn red lg")}<span class="when">{CAL}Sat 7.30pm and Sun 10am <i></i> Touch Centre</span></div>
  </div>
  <div class="hstats"><div class="wrap hsgrid">
    <div><b>40</b><span>years in Singapore,<br>since 1986</span></div>
    <div><b>5</b><span>congregations,<br>one church family</span></div>
    <div><b>1,600</b><span>seats at Touch Centre,<br>our home since 1993</span></div>
    <div><b>943</b><span>baptised in 2003,<br>our most in one year</span></div>
  </div></div>
</section>

<section class="sec" id="for-you"><div class="wrap">
  <div class="shead"><div><p class="kick">For every generation</p><h2>There's a place<br>for you here.</h2></div>
  <p>Come to a weekend service. Bring your kids and your teens. Or worship in Mandarin or Hokkien. Pick where you fit.</p></div>
  <div class="bento">
    {card("wide solo", "Weekend services", "First-time guests / English and Bilingual", "Find your seat this weekend.",
          "Saturday 7.30pm in English. Sunday 10am in Mandarin and English. About two hours, with prayer at the end.",
          cta("Plan your visit", "btn red"), img("worship-hands.jpg", "Hands raised in worship"))}
    {card("", "GKidz", "Parents / 18 months to 12 years", "Kids learn to love God here.",
          "Classes run while you worship, at the 7.30pm and 10am services.",
          btn("visit.html#gkidz", "See GKidz classes", "btn line-w"), img("dsc_8218.jpg", "Children and leaders at a GKidz event"))}
    {card("", "Youth", "Teens / ages 13 to 19", "Saturdays at 5pm are yours.",
          "Encounter God. Empower Youth. Engage Community. Enjoy Family.",
          btn("ministries.html#youth", "Meet FCBC Youth", "btn line-w"), img("dscf0487.jpg", "Young people at a youth service"))}
    {card("wide", "Chinese and Hokkien", "Mandarin and Hokkien speakers / Sun 10am and Sat 2.30pm", "Worship in your own language.",
          "Our Bilingual service started in 1993. Our Hokkien service started in 2000 with 30 people. Today about 600 worship there.",
          btn("ministries.html#chinese", "See Chinese and Hokkien services", "btn line-w"), img("img_5497.jpg", "A bilingual service at Touch Centre"))}
  </div>
</div></section>

<section class="sec tint story"><div class="wrap split2">
  {img("ig-baptism-pool.jpg", "A boy is baptised as two FCBC members stand with him in the water", "simg")}
  <div><p class="kick">Our story</p><h2>Faithful then.<br>Faithful now.</h2>
  <p>We could tell you about our 1,600-seat Touch Centre, or the 943 people baptised in a single year. <b>But it has never been about numbers. It has always been about people meeting Jesus.</b></p>
  <p>In 1986, Apostle Lawrence Khong and Rev Dr Nina Khong started FCBC. That same year our volunteers began caring for latchkey kids, and <b>TOUCH Community Services was born.</b></p>
  <p>And it is still happening. In November, we celebrated with <b>95 friends who joined the FCBC family</b> through baptism or transfer.</p>
  <p>Forty years on, our mission has not changed: <b>To Preach the Gospel, To Build the Church, To Serve the Nations, To Bless Society.</b></p>
  <p>Today Senior Pastor Daniel Khong and Deputy Senior Pastor Serene Tang lead the FCBC family. And there is a seat for you.</p>
  <p>{need("photo of Senior Pastor Daniel Khong and Deputy Senior Pastor Serene Tang")}</p>
  <div class="acts">{btn("about.html", "Read our story")}{ext("https://www.youtube.com/watch?v=oPZT3lWGhOE", "Watch our 40th anniversary service", "tlink")}</div></div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="shead"><div><p class="kick">In their own words</p><h2>God is still<br>changing lives.</h2></div>
  <p>Members who serve in our Special People Ministry, quoted from FCBC's website.</p></div>
</div>
<div class="qrow" tabindex="0" role="region" aria-label="Stories from FCBC members, scroll sideways">
  {quote("12 years", "Serving in SPM", "Joanna, the sister whom I saw at the service, taught me all that I need to know, from pushing wheelchairs, guiding the visually-impaired, to at a later stage, leading a large group in worshipping and sharing the Word. I thank God for His grace that He has chosen me to be a part of His ministry.", "Annie Lim", "Special People Ministry volunteer")}
  {quote("Equally loved", "In God's eyes", "Though they may be physically challenged in some ways, I believe that in God's eyes, they are equally loved. I hope more members will also share the same heart in building and helping out in SPM. I hope that one day, each of them will be confident and spirit-led to be a leader.", "An Li Ming", "Special People Ministry volunteer")}
  {quote("Healed in 1999", "Now serving others", "I am not a perfect person, but I had once experienced God's healing in 1999 and I decided to serve other people with the love that He has given me.", "Andy Lee Heok Her", "Special People Ministry volunteer")}
  <figure class="q"><p class="qbig">Your story</p><p class="qsmall">First visit</p><blockquote>{need("a newcomer's story, with their name and permission")}</blockquote></figure>
</div>
<div class="wrap"><p class="fine">Paragraphs quoted in full from FCBC's Special People Ministry page.</p></div>
</section>

<section class="sec feature"><div class="wrap split2 rev">
  <div><p class="kick">This Christmas at FCBC</p><h2>A Son<br>is given.</h2>
  <p>A sermon series on Isaiah 9:6. Wonderful Counsellor. Mighty God. Everlasting Father. Watch it before you visit, or hear it in person this weekend.</p>
  <div class="acts">{btn("https://www.youtube.com/watch?v=lSddDPRNCd8", "Watch the latest", "btn red", True)}{btn("visit.html", "Plan your visit", "btn line")}</div>
  <div class="mini">{img("yt_oPZT3lWGhOE.jpg", "", "mthumb") if (m.SRC / "yt_oPZT3lWGhOE.jpg").exists() else ""}<div><p class="kick">40th anniversary</p><b>Our Call: Faithful Then, Faithful Now</b><span class="msub">Celebrated as one family across 5 services, 28 to 30 August 2026.</span>{ext("https://www.youtube.com/watch?v=oPZT3lWGhOE", "Watch the service", "tlink")}</div></div></div>
  {img("yt_lSddDPRNCd8.jpg", "A Son is Given sermon series artwork", "fimg")}
</div></section>

<section class="dark2"><div class="wrap">
  <p class="kick light">Beyond Sunday</p>
  <h2>To serve the nations.<br><em>To bless society.</em></h2>
  <div class="split2 dk">
    {img("howtocontribute_0.jpg", "An FCBC mission team teaching a class", "simg")}
    <div><p class="dlead">Two parts of our mission, lived out in Singapore and beyond.</p>
    <ol class="nlist">
      <li><span>01</span><div><h3>TOUCH Community Services.</h3><p>Started by FCBC volunteers in 1986 to care for latchkey kids. A registered charity since 1992.</p></div></li>
      <li><span>02</span><div><h3>Special People Ministry.</h3><p>Since 1989. A place where the deaf and people with disabilities worship freely, at Bukit Merah.</p></div></li>
      <li><span>03</span><div><h3>Missions.</h3><p>FCBC Sendai in Japan since 2014, plus short mission trips and the year-long Gideonite programme.</p></div></li>
    </ol>
    <div class="acts">{btn("https://fcbc.sg/volunteer", "Volunteer with us", "btn red", True)}{ext("https://www.fcbc.org.sg/g12-and-missions/participating-g12-mission-trips", "Join a mission trip", "tlink light")}</div></div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="shead"><div><p class="kick">Recent sermons</p><h2>Watch before<br>you visit.</h2></div>
  <p>Messages from our English, Bilingual, Youth and Hokkien services.</p></div>
  <div class="sgrid3">{"".join(m.sermon(*s) for s in m.SERMONS[4:7])}</div>
  <div class="acts">{btn("watch.html", "All sermons", "btn line")}</div>
</div></section>

<section class="sec signup"><div class="wrap"><div class="scard2">
  <div><p class="kick light">WhatsApp / free</p><h2>Get FCBC news on your phone.</h2></div>
  <div><p>Join FCBC's WhatsApp channel for news and updates from church.</p>
  <div class="acts">{btn("https://fcbc.sg/WAEng", "Join the English channel", "btn red", True)}{ext("https://fcbc.sg/WAChi", "Chinese channel", "tlink light")}</div></div>
</div></div></section>'''


DM_CSS = r"""
/* ===== Dan Martell-style layer ===== */
:root{--blue:#ED1F33;--soft:#f3f5f6;--ink:#0d0f11;--mute:#5b6168;--line:#e3e6e8}
h1,h2,.qbig{font-family:"Archivo",Impact,"Arial Narrow",sans-serif;font-stretch:62%;font-variation-settings:"wdth" 62;font-weight:900;text-transform:uppercase;letter-spacing:-.005em;line-height:.9}
h2{font-size:clamp(44px,6.4vw,84px);max-width:none}
h1 em,h2 em{font-style:normal;color:var(--red)}
.kick{font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--mute);margin-bottom:14px}
.kick.light{color:#d9d4d2}
.btn{border-radius:999px;font-size:15px;font-weight:700;min-height:48px;padding:12px 24px}
.btn .ar{display:none}
.btn.line{border:2px solid var(--ink);color:var(--ink)}
.btn.line-w{border:2px solid rgba(255,255,255,.85);color:#fff}.btn.line-w:hover{background:#fff;color:var(--ink)}
.tlink{display:inline-flex;align-items:center;min-height:44px;font-weight:700;font-size:15px;color:var(--ink);text-decoration:underline;text-underline-offset:6px;text-decoration-thickness:2px}
.tlink.light{color:#fff}
.acts{display:flex;flex-wrap:wrap;align-items:center;gap:14px 24px;margin-top:28px}
.notice{background:var(--soft)}
.hdr{background:#fff}
/* hero */
.hero{display:block;min-height:0;background:#000;text-align:center;padding:0;position:relative}
.hero:after{display:none}
.hero-img{position:relative;display:block;width:100%;height:clamp(340px,48vw,640px);object-fit:cover;object-position:68% 28%;
 -webkit-mask-image:linear-gradient(180deg,#000 55%,transparent 100%);mask-image:linear-gradient(180deg,#000 55%,transparent 100%)}
.hero-in{position:relative;z-index:2;margin-top:clamp(-220px,-14vw,-90px);padding:0 22px 44px}
.hero h1{color:#fff;font-size:clamp(52px,7.4vw,112px);max-width:17ch;margin:0 auto}
.hsub{color:#e7e2e0;font-size:clamp(18px,1.6vw,21px);margin:18px auto 0;max-width:36em}
.hrow2{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:14px 26px;margin-top:28px}
.when{display:inline-flex;align-items:center;gap:10px;color:#fff;font-weight:600;font-size:16px}
.when svg{width:20px;height:20px}.when i{width:1px;height:18px;background:#777;display:inline-block}
.hstats{border-top:1px solid #2a2a2a;padding:26px 0}
.hsgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.hsgrid div{display:flex;align-items:center;justify-content:center;gap:12px;text-align:left}
.hsgrid b{font-family:"Archivo",Impact,sans-serif;font-stretch:62%;font-variation-settings:"wdth" 62;font-weight:900;font-size:44px;color:#fff;line-height:1}
.hsgrid span{color:#bdb7b5;font-size:13px;line-height:1.3}
/* section head: big title left, short text right */
.shead{display:grid;grid-template-columns:1.3fr 1fr;gap:40px;align-items:end;margin-bottom:44px}
.shead>p{color:var(--mute);max-width:30em}
/* bento */
.bento{display:grid;grid-template-columns:2fr 1fr;gap:16px}
.bento .bcard:nth-child(3){grid-column:1}.bento .bcard:nth-child(4){grid-column:2/3}
.bento{grid-template-areas:"a b" "c d"}
.bento .bcard:nth-child(1){grid-area:a}.bento .bcard:nth-child(2){grid-area:b}.bento .bcard:nth-child(3){grid-area:c}.bento .bcard:nth-child(4){grid-area:d}
@media(min-width:761px){.bento{grid-template-columns:1fr 1fr 1fr;grid-template-areas:"a a b" "c d d"}}
.bcard{position:relative;min-height:440px;border-radius:14px;overflow:hidden;color:#fff;display:flex;flex-direction:column;justify-content:space-between;background:#111}
.bcard img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .5s}
.bcard:hover img{transform:scale(1.03)}
.bshade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 30%,rgba(0,0,0,.82) 100%)}
.blabel{position:relative;z-index:2;padding:22px 24px;font-size:20px;font-weight:700}
.bbody{position:relative;z-index:2;padding:0 24px 24px}
.btag{font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#e8e2e0}
.bbody h3{font-family:var(--body);font-size:26px;font-weight:700;color:#fff;margin-top:8px;line-height:1.15;letter-spacing:-.01em}
.bbody p:not(.btag){font-size:15px;color:#ece7e5;margin:8px 0 16px;max-width:34em}
.bcard.solo img{left:auto;width:60%}
.bcard.solo .bshade{background:linear-gradient(90deg,#111 40%,rgba(17,17,17,0) 62%)}
.bcard.solo .bbody{max-width:46%}
.bcard.solo:hover img{transform:none}
.dock .btn{white-space:nowrap;flex:none}
.dock .dtext{line-height:1.3}
.nlist.light li{border-top:1px solid var(--line)}.nlist.light li>span{color:#B00E1F}
.forms{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:28px}.forms h3{font-size:21px}.forms .acts{margin-top:12px}
@media(max-width:760px){.forms{grid-template-columns:1fr}}.nlist.light h3{color:var(--ink)}
.bcard video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
video.clip{background:#111;display:block}
.hero img.hero-img{object-position:50% 74%;-webkit-mask-image:linear-gradient(180deg,#000 78%,transparent 100%);mask-image:linear-gradient(180deg,#000 78%,transparent 100%)}
.hero:has(img.hero-img) .hero-in{margin-top:clamp(-90px,-5vw,-36px);padding-top:0}
.bcard.solo video{left:auto;width:60%}
.hero{position:relative}
.vpause{position:absolute;z-index:3;right:16px;top:16px;width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.5);background:rgba(0,0,0,.45);color:#fff;font-size:14px;cursor:pointer;display:grid;place-items:center}
.vpause:hover{background:rgba(0,0,0,.7)}
/* story */
.split2{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.split2.rev{grid-template-columns:1.1fr .9fr}
.simg{width:100%;border-radius:14px;aspect-ratio:4/5;object-fit:cover}
.story p:not(.kick){margin-top:16px;color:#33383d;max-width:34em}
.story b{color:var(--ink)}
/* quotes row */
.qrow{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px max(22px,calc((100% - 1200px)/2)) 16px;scrollbar-width:thin}
.q{flex:0 0 min(360px,84%);scroll-snap-align:start;background:var(--soft);border-radius:14px;padding:26px;display:flex;flex-direction:column;margin:0}
.qbig{font-size:46px;color:var(--ink)}
.qsmall{font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--mute);margin-top:6px}
.q blockquote{margin-top:16px;font-size:15.5px;line-height:1.6;color:#33383d;flex:1}
.q figcaption{margin-top:18px;padding-top:14px;border-top:1px solid var(--line)}
.q figcaption b{display:block;color:var(--ink)}.q figcaption span{font-size:14px;color:var(--mute)}
.qrow:focus-visible{outline-offset:-3px}
/* feature */
.feature{background:#fbeeee}
.feature p:not(.kick){margin-top:16px;max-width:34em;color:#33383d}
.fimg{width:100%;border-radius:14px;box-shadow:0 30px 60px rgba(80,0,0,.18)}
.mini{display:flex;gap:16px;align-items:center;margin-top:36px;padding-top:24px;border-top:1px solid #ecd3d3}
.mini .mthumb{width:120px;border-radius:8px;aspect-ratio:16/9;object-fit:cover}
.mini .msub{display:block;font-size:14px;color:var(--mute)}.mini .kick{margin:0 0 2px}.mini b{display:block;color:var(--ink)}
/* dark block */
.dark2{background:#000;color:#cfcac8;padding:var(--s6) 0}
.dark2 h2{color:#fff}
.split2.dk{margin-top:48px;align-items:start}
.dlead{font-size:19px;color:#e7e2e0}
.nlist{list-style:none;margin-top:20px}
.nlist li{display:flex;gap:18px;padding:20px 0;border-top:1px solid #2c2c2c}
.nlist li>span{color:var(--red);font-weight:700;font-size:14px;padding-top:4px}
.nlist h3{color:#fff;font-size:21px;font-family:var(--body);font-weight:700}
.nlist p{color:#bdb7b5;margin-top:4px;font-size:16px}
/* sermons */
.sgrid3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.sgrid3 .smeta b{font-family:var(--body);font-size:19px}
/* signup card */
.scard2{background:#0d0f11 url(img/heart.png) right -40px bottom -60px/260px no-repeat;border-radius:16px;padding:48px;display:grid;grid-template-columns:1.2fr 1fr;gap:40px;align-items:center;color:#cfcac8}
.scard2 h2{color:#fff;font-size:clamp(36px,4.4vw,56px)}
.scard2 p:not(.kick){font-size:18px}
/* sticky invite bar (desktop and phone) */
.dock{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:45;background:var(--red-ink);color:#fff;justify-content:center;align-items:center;gap:18px;padding:10px 16px;transform:translateY(110%);transition:transform .25s}
.dock.show{transform:none}
.dock .dtext{font-weight:600;font-size:15px}
.dock .btn{background:#000;color:#fff;min-height:44px;font-size:14px;padding:10px 18px;box-shadow:none;width:auto}
.ftr{padding-bottom:90px}
/* inner pages pick up the same type */
.phead h1{font-size:clamp(48px,6vw,88px)}
.ftr h2{font-family:var(--body);font-stretch:normal;font-variation-settings:normal;text-transform:uppercase;line-height:1.2}
/* Warm sand background instead of white (change these three to try another accent) */
:root{--paper:#F6EEE3;--cream:#ECDFCF;--soft:#fffdf9;--line:#e2d5c4}
body,.hdr,.menu,.menu-btn{background:var(--paper)}
.notice,.tint{background:var(--cream)}
.hdr{border-bottom-color:var(--line)}
.q,.chip,.flag,.forms .btn.line{background:var(--soft)}
.feature{background:#F3DCD6}
.mini{border-top-color:#e4c4bd}
@media(max-width:1080px){.hsgrid{grid-template-columns:1fr 1fr;row-gap:22px}.sgrid3{grid-template-columns:1fr 1fr}}
@media(max-width:760px){
 .hero-in{margin-top:-80px;padding-bottom:32px}
 .hero:has(img.hero-img) .hero-in{margin-top:-28px}
 .bcard.solo video{width:100%;height:52%;inset:0 0 auto 0}
 .hero h1{font-size:54px}
 .hrow2 .btn{flex:none}
 .hsgrid div{justify-content:flex-start}.hsgrid b{font-size:34px}
 .shead{grid-template-columns:1fr;gap:14px;margin-bottom:28px}
 h2{font-size:48px}
 .bento{grid-template-columns:1fr;grid-template-areas:"a" "b" "c" "d"}
 .bcard{min-height:420px}
 .bcard.solo{min-height:560px}.bcard.solo img{width:100%;height:52%;inset:0 0 auto 0}
 .bcard.solo .bshade{background:linear-gradient(180deg,rgba(17,17,17,0) 38%,#111 54%)}.bcard.solo .bbody{max-width:none}
 .split2,.split2.rev{grid-template-columns:1fr;gap:32px}
 .simg{aspect-ratio:4/3}
 .sgrid3{grid-template-columns:1fr}
 .scard2{grid-template-columns:1fr;padding:32px 24px;gap:12px}
 .acts .btn{flex:none}
 .dock{display:flex;left:0;right:0;bottom:0;gap:12px;padding:10px 12px}.dock .dtext{font-size:13px}.dock .btn{width:auto;font-size:13px;padding:10px 14px}
}
@media(max-width:360px){.dock .dtext{display:none}}
"""


CELL_FORM = "https://docs.google.com/forms/d/e/1FAIpQLSfXcOEmrV9CPuW2gLQ8zXklGYPolKOi3LJGeohiS8LikHU-2A/viewform"
FORMS = "https://www.fcbc.org.sg/sites/default/files/"
m.DESC.update({
    "cell-groups.html": "Find a cell group at FCBC: a few people who pray, read the Bible and care for each other. How to join.",
    "encounter.html": "Encounter Weekend at FCBC: a weekend set apart to meet God. What happens and how to register.",
    "baptism.html": "Get baptised at FCBC: send the membership form, attend one class, then be baptised at Touch Centre.",
})


def mail(addr):
    return f'<a class="inline" href="mailto:{addr}">{addr}</a>'


def extra_pages():
    cell = m.phead("Find a cell group near you", "A few people who pray, read the Bible and look out for each other. It is where church starts to feel like family.", "dscf6981.jpg") + f'''
<section class="sec"><div class="wrap split2">
  <div><p class="kick">Why cell groups</p><h2>Church is more than Sunday.</h2>
  <p class="body">FCBC has been a cell church since 1988. On the weekend we worship together as one big family. In a cell group you get to know a few people well, and they get to know you.</p>
  <p class="body">Since 2002, our cell groups have followed the G12 vision: to go and make disciples of all nations.</p></div>
  {img("ig-40th-family.jpg", "The FCBC family together for the 40th anniversary", "rimg")}
</div></section>
<section class="sec tint"><div class="wrap narrow">
  <h2>How to join a cell group.</h2>
  <ol class="hsteps">
    <li><b>Fill in the form.</b> It is FCBC's own "Find me a cell group" form.</li>
    <li><b>Get matched.</b> FCBC uses your answers to find a group that suits you.</li>
    <li><b>Go to your first meeting.</b> Meet the people you will grow with.</li>
  </ol>
  <div class="acts">{ext(CELL_FORM, "Open the cell group form", "btn red")}<a class="tlink" href="mailto:connectwithus@fcbc.org.sg">Ask us first by email</a></div>
  <p class="fine">The form opens on Google Forms, run by FCBC.</p>
</div></section>
<section class="sec"><div class="wrap">
  <h2>Cell groups for every stage.</h2>
  <ul class="mlist">
    <li><a href="ministries.html#youth"><b>Teens, 13 to 19</b><span>Youth cells meet in schools and neighbourhoods, and on Saturdays at 5pm at Touch Centre.</span>{ARROW}</a></li>
    <li><a href="ministries.html#chinese"><b>Mandarin and Hokkien</b><span>Services in Mandarin on Sunday 10am and in Hokkien on Saturday 2.30pm.</span>{ARROW}</a></li>
    <li><a href="ministries.html#spm"><b>Deaf and special needs</b><span>The Special People Ministry meets at Blk 162 Bukit Merah Central.</span>{ARROW}</a></li>
  </ul>
</div></section>'''
    m.page("cell-groups.html", "Find a cell group", cell, "next-steps.html")

    objs = ["Experience repentance and the assurance of salvation", "Receive inner healing", "Be freed of past bondages", "Be filled with the Holy Spirit", "Receive visions"]
    enc = m.phead("Encounter Weekend", "A weekend set apart to meet God. For anyone who wants to go deeper after coming to FCBC.", "worship-hands.jpg", "70% 30%") + f'''
<section class="sec"><div class="wrap split2">
  <div><p class="kick">What happens</p><h2>Five things God can do in one weekend.</h2>
  <ol class="nlist light">{"".join(f'<li><span>{i:02d}</span><div><h3>{o}.</h3></div></li>' for i, o in enumerate(objs, 1))}</ol></div>
  {img("worship-blue.jpg", "Worship leaders on stage under blue lights", "rimg")}
</div></section>
<section class="sec tint"><div class="wrap narrow">
  <h2>How to sign up.</h2>
  <ol class="hsteps">
    <li><b>Find the next date.</b> Encounter Weekends are listed on FCBC's Equipping Schedule.</li>
    <li><b>Register before the closing date.</b> Each weekend has its own registration period.</li>
    <li><b>Questions?</b> Email Felicia Lee or Michael Leong at {mail("equip_admin@fcbc.org.sg")}.</li>
  </ol>
  <p class="body">{need("the next Encounter Weekend dates")}</p>
  <div class="acts">{ext("https://www.fcbc.org.sg/equipping/equipping-schedule", "See the Equipping Schedule", "btn red")}<a class="tlink" href="next-steps.html">Back to next steps</a></div>
</div></section>'''
    m.page("encounter.html", "Encounter Weekend", enc, "next-steps.html")

    bap = m.phead("Get baptised at FCBC", "Three steps: send the form, attend one class, then be baptised at Touch Centre.", "ig-baptism-pool.jpg", "50% 35%") + f'''
<section class="sec"><div class="wrap split2">
  <div><p class="kick">Three steps</p><h2>How to get baptised.</h2>
  <ol class="hsteps">
    <li><b>Send the form.</b> Fill in the membership application below and email it to {mail("membership@fcbc.org.sg")}. FCBC does not accept forms in person.</li>
    <li><b>Attend one class.</b> The New Members' and Baptism Class runs on a Sunday, 1pm to 4pm. Lunch is provided.</li>
    <li><b>Be baptised.</b> At the Baptism Service for your congregation at Touch Centre: Youth, English or Bilingual.</li>
  </ol></div>
  {img("ig-baptism-declaration.jpg", "New believers stand before the stage as the baptism declaration is read", "rimg")}
</div></section>
<section class="sec tint" id="forms"><div class="wrap narrow">
  <h2>Download the membership form.</h2>
  <p class="body">Use the same form whether you are joining by baptism, transfer or statement.</p>
  <div class="forms">
    <div><h3>Adults</h3><div class="acts">{ext(FORMS + "adult_membership_application_form_english_15032024.pdf", "English form (PDF)", "btn line")}{ext(FORMS + "adult_membership_application_form_chinese_15032024.pdf", "Chinese form (PDF)", "btn line")}</div></div>
    <div><h3>Children</h3><div class="acts">{ext(FORMS + "child_membership_application_form_eng_31082022.pdf", "English form (PDF)", "btn line")}{ext(FORMS + "child_membership_application_form_chi_31082022.pdf", "Chinese form (PDF)", "btn line")}</div></div>
  </div>
</div></section>
<section class="sec" id="dates"><div class="wrap narrow">
  <h2>Baptism dates.</h2>
  <p class="body">In 2026 there were five Baptism Service weekends at Touch Centre. The last ones were on 21 and 22 November. Register by the closing date, about two months before each service.</p>
  <p class="body">{need("the 2027 baptism schedule")}</p>
  <p class="fine">Questions? Call {"<a class=inline href=tel:+6564249400>6424 9400</a>"} or email {mail("membership@fcbc.org.sg")}.</p>
  <blockquote class="verse">"Therefore go and make disciples of all nations, baptising them in the name of the Father and of the Son and of the Holy Spirit."<cite>Matthew 28:19</cite></blockquote>
</div></section>'''
    m.page("baptism.html", "Get baptised", bap, "next-steps.html")


LINKS = [
    ('href="https://www.fcbc.org.sg/pastoral-care/join-a-cell-group"', 'href="cell-groups.html"'),
    ('href="https://www.fcbc.org.sg/equipping/equipping-schedule" class="btn red"', 'href="encounter.html" class="btn red"'),
    ('href="https://www.fcbc.org.sg/pastoral-care/baptism"', 'href="baptism.html"'),
    ('href="next-steps.html#cell"', 'href="cell-groups.html"'),
    ('href="next-steps.html#encounter"', 'href="encounter.html"'),
    ('href="next-steps.html#baptism"', 'href="baptism.html"'),
    ("Find me a cell group ", "Find a cell group "),
    ("See upcoming dates ", "What happens at Encounter "),
    ("Baptism dates and forms ", "How to get baptised "),
    ("Email the membership application to membership@fcbc.org.sg.", 'Email the membership application to <a class="inline" href="mailto:membership@fcbc.org.sg">membership@fcbc.org.sg</a>.'),
    ("Questions? Email equip_admin@fcbc.org.sg", 'Questions? Email <a class="inline" href="mailto:equip_admin@fcbc.org.sg">equip_admin@fcbc.org.sg</a>'),
    ("Write to connectwithus@fcbc.org.sg", 'Write to <a class="inline" href="mailto:connectwithus@fcbc.org.sg">connectwithus@fcbc.org.sg</a>'),
]


# Short silent loops in place of some photos. Stock footage (Mixkit, free licence) standing in for FCBC's own clips.
CLIPS = {
    "index.html": [("worship-hands.jpg", "worship"), ("dsc_8218.jpg", "kids"), ("dscf0487.jpg", "youth"), ("howtocontribute_0.jpg", "serve")],
    "cell-groups.html": [("dscf6981.jpg", "prayer")],
    "visit.html": [("worship-blue.jpg", "mrt")],
}
VID_JS = """<script>(function(){var calm=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var vs=[].slice.call(document.querySelectorAll('video.clip'));
vs.forEach(function(v){if(calm){v.removeAttribute('autoplay');v.pause();return;}
if('IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){if(v.dataset.off)return;if(e.isIntersecting){var p=v.play();if(p&&p.catch)p.catch(function(){});}else v.pause();});}).observe(v);}});
document.querySelectorAll('.vpause').forEach(function(b){var v=b.parentNode.querySelector('video.clip');if(!v)return;
function lab(){var off=v.paused;b.setAttribute('aria-label',off?'Play background video':'Pause background video');b.innerHTML=off?'&#9654;':'&#10074;&#10074;';}
if(calm){v.dataset.off=1;}lab();
b.addEventListener('click',function(){if(v.paused){delete v.dataset.off;v.play();}else{v.dataset.off=1;v.pause();}lab();});
v.addEventListener('play',lab);v.addEventListener('pause',lab);});})();</script>"""


def add_clips(name, t):
    import re, shutil
    for pic, clip in CLIPS.get(name, []):
        mt = re.search(r'<img src="img/' + re.escape(pic) + r'"([^>]*)>', t)
        if not mt:
            raise SystemExit(f"{name}: {pic} not found")
        attrs = mt.group(1)
        cls = re.search(r'class="([^"]*)"', attrs)
        sty = re.search(r'style="[^"]*"', attrs)
        v = (f'<video class="clip {cls.group(1) if cls else ""}" autoplay muted loop playsinline preload="metadata" aria-hidden="true" '
             f'poster="vid/{clip}.jpg" width="1280" height="720"{(" " + sty.group(0)) if sty else ""}><source src="vid/{clip}.mp4" type="video/mp4"></video>')
        if cls and "hero-img" in cls.group(1):
            v += '<button class="vpause" type="button" aria-label="Pause background video">&#10074;&#10074;</button>'
        t = t[:mt.start()] + v + t[mt.end():]
    if name in CLIPS:
        t = t.replace("</body>", VID_JS + "</body>")
    return t


def run():
    m.CSS = m.CSS + DM_CSS
    m.build()
    m.NEEDED.clear()
    import shutil
    (m.OUT / "vid").mkdir(exist_ok=True)
    for c in (m.SRC.parent / "fcbc-clips").iterdir():
        shutil.copy(c, m.OUT / "vid" / c.name)
    m.page("index.html", "Home", HOME)
    extra_pages()
    for f in m.OUT.glob("*.html"):
        t = f.read_text()
        for x, y in LINKS:
            t = t.replace(x, y)
        t = add_clips(f.name, t)
        t = t.replace("family=Archivo:wght@700;900&", "family=Archivo:wdth,wght@62..125,700..900&")
        t = t.replace('<div class="dock" aria-hidden="true">', '<div class="dock" aria-hidden="true"><span class="dtext">Join us this weekend: Sat 7.30pm or Sun 10am at Touch Centre</span>')
        if f.name == "next-steps.html":
            a = t.index('<blockquote class="verse">"Go and make disciples')
            b = t.index("</blockquote>", a) + len("</blockquote>")
            t = t[:a] + img("ig-baptism-declaration.jpg", "New believers stand before the stage as the baptism declaration is read", "rimg") + t[b:]
        f.write_text(t)
    names = sorted(f.name for f in m.OUT.glob("*.html") if f.name != "404.html")
    (m.OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{m.BASE}{'' if n == 'index.html' else n}</loc></url>\n" for n in names) + "</urlset>\n")
    return list(dict.fromkeys(m.NEEDED))


if __name__ == "__main__":
    print("NEEDED on home:", *run(), sep="\n - ")
