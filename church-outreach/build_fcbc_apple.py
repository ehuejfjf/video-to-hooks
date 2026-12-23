"""FCBC concept, Apple-style UI variant.

Same true content as build_fcbc_site.py (v2), restyled with Apple's layout language:
thin translucent menu bar, centred headlines with one pill button and one "›" link,
large rounded photo tiles on light grey, generous white space, system font first.
FCBC's own red, heart logo and photos stay, so it still looks like FCBC.

Run: python3 build_fcbc_apple.py   ->   mockups/fcbc-apple/
"""
from pathlib import Path
import build_fcbc_site as m

HERE = Path(__file__).parent
m.OUT = HERE / "mockups" / "fcbc-apple"
img, cta, ext, need, PLAY = m.img, m.cta, m.ext, m.need, m.PLAY
TC = m.VENUES["tc"]


def more(href, text, external=False):
    return ext(href, text, "more") if external else f'<a class="more" href="{href}">{text}</a>'


def tile(cls, title, sub, links, pic):
    return f'<article class="tile {cls}"><div class="tcopy"><h2>{title}</h2><p>{sub}</p><div class="tlinks">{links}</div></div>{pic}</article>'


HOME = f'''
<section class="hero">
  <div class="hcopy">
    <p class="eyebrow">Faith Community Baptist Church, Singapore</p>
    <h1>A church home for your whole family.</h1>
    <p class="hsub">Join the FCBC family this weekend. Saturday 7.30pm or Sunday 10am at Touch Centre, Marine Parade.</p>
    <div class="tlinks">{cta("Plan your visit", "btn red")}{more("#times", "See service times")}</div>
  </div>
  {img("worship-hands.jpg", "A worship leader sings with her hand raised during a service", "hero-img", ' fetchpriority="high"')}
</section>

<section class="stats" aria-labelledby="st"><div class="wrap">
  <h2 id="st">Faithful then. Faithful now.</h2>
  <p class="psub">God has been faithful to FCBC for 40 years. This is what that looks like today.</p>
  <div class="sgrid4">
    <div><i>01</i><b>40</b><span>years in Singapore, since 1986</span></div>
    <div><i>02</i><b>5</b><span>congregations: English, Chinese, Hokkien, youth and kids</span></div>
    <div><i>03</i><b>1,600</b><span>seats at Touch Centre, our home since 1993</span></div>
    <div><i>04</i><b>943</b><span>people baptised in 2003, our most in a single year</span></div>
  </div>
</div></section>

<section class="fit"><div class="wrap">
  <h2>FCBC is for you if...</h2>
  <ol class="fitlist">
    <li><span>01</span><h3>New to church, or coming back.</h3><p>You have never been to church, or it has been a long time. You are welcome here, just as you are today.</p></li>
    <li><span>02</span><h3>Looking for people, not a crowd.</h3><p>You want friends who know your name and pray with you. That is what our cell groups are for.</p></li>
    <li><span>03</span><h3>Bringing the whole family.</h3><p>Kids go to GKidz. Teens go to Youth. Grandparents can worship in Mandarin or Hokkien.</p></li>
  </ol>
  <p class="fitnote">If one of these is you, keep reading. If you are ready now, <a class="inline" href="visit.html">plan your visit</a>.</p>
</div></section>

<section class="times" id="times"><div class="wrap">
  <h2>Pick the service that fits you.</h2>
  <p class="psub">All four meet at Touch Centre, 3 Marine Parade Central. Nearest MRT: <span class="mrt"><span>TE26</span>Marine Parade</span></p>
  <div class="cards">
    <div class="card"><span class="day">Saturday</span><b>7.30pm</b><h3>English</h3><p>With GKidz for children</p></div>
    <div class="card"><span class="day">Sunday</span><b>10am</b><h3>Bilingual</h3><p>Mandarin and English, with GKidz</p></div>
    <div class="card"><span class="day">Saturday</span><b>5pm</b><h3>Youth</h3><p>For ages 13 to 19</p></div>
    <div class="card"><span class="day">Saturday</span><b>2.30pm</b><h3>Hokkien</h3><p>Worship in Hokkien</p></div>
  </div>
  <div class="tlinks c">{cta("Plan your visit", "btn red")}{more("visit.html#locations", "Suntec and Bukit Merah times")}</div>
  <ul class="yes" aria-label="Good to know">
    <li>Doors open 20 to 30 minutes before each service</li>
    <li>Our welcome team will show you where to go</li>
    <li>GKidz runs during the 7.30pm and 10am services</li>
    <li>A short walk from Marine Parade MRT</li>
  </ul>
</div></section>

<section class="tiles" aria-label="Life at FCBC">
  {tile("light wide", "Your first visit takes about two hours.", "Live worship, a message from the Bible, and prayer at the end for anyone who wants it.",
        cta("Plan your visit", "btn red") + more("visit.html#faq", "First-time questions"),
        img("hosts-screen.jpg", "Two service hosts welcome the congregation on stage"))}
  {tile("dark", "This Christmas: A Son is Given.", "A series on Isaiah 9:6. Watch it before you come.",
        more("https://www.youtube.com/watch?v=lSddDPRNCd8", "Watch the latest", True) + more("watch.html", "All sermons"),
        img("yt_lSddDPRNCd8.jpg", "A Son is Given sermon series artwork"))}
  {tile("light", "GKidz: church your kids will love.", "Classes from 18 months to 12 years, while you worship.",
        more("visit.html#gkidz", "See the GKidz classes"), img("dsc_8218.jpg", "Children and leaders at a GKidz event"))}
  {tile("light", "Youth: Saturdays at 5pm.", "For ages 13 to 19. Encounter God. Empower Youth. Engage Community. Enjoy Family.",
        more("ministries.html#youth", "Meet FCBC Youth"), img("dscf0487.jpg", "Young people worshipping at a youth service"))}
  {tile("dark", "Do life together in a cell group.", "A cell church since 1988. Meet each week to pray, read the Bible and care for each other.",
        more("next-steps.html#cell", "Find a cell group"), img("dscf6981.jpg", "Young people in a cell group smiling together"))}
</section>

<section class="story"><div class="wrap">
  <h2>From 1986 to five congregations today.</h2>
  <p class="psub">Here is our story so far.</p>
  <ol class="tl">
    <li><b>1986</b><p>FCBC begins. Our volunteers start caring for latchkey kids, the start of TOUCH Community Services.</p></li>
    <li><b>1988</b><p>We become a cell church.</p></li>
    <li><b>1993</b><p>Touch Centre opens in Marine Parade, with 1,600 seats.</p></li>
    <li><b>2003</b><p>943 people are baptised, the most in our history.</p></li>
    <li><b>2014</b><p>We plant FCBC Sendai in Japan.</p></li>
    <li><b>2019</b><p>Senior Pastor Daniel Khong and Deputy Senior Pastor Serene Tang lead the church.</p></li>
    <li><b>2026</b><p>We turn 40. Our call: faithful then, faithful now.</p></li>
  </ol>
  <div class="mission"><h3>Our mission has not changed.</h3>
    <p>To Preach the Gospel<br>To Build the Church<br>To Serve the Nations<br>To Bless Society</p></div>
  <div class="tlinks c">{more("https://www.youtube.com/watch?v=oPZT3lWGhOE", "Watch our 40th anniversary service", True)}{more("about.html", "Read our full story")}</div>
</div></section>

<section class="quote-sec"><div class="wrap">
  <h2>In their own words.</h2>
  <blockquote class="real">"I enjoy serving in SPM as I can share with a group of men and women who come to service faithfully every week. I see the joy in their eyes as they join in the worship session and I hope to help them grow deeper in the Lord, and help them grow in the Word, so that they are also empowered by the Holy Spirit."
  <cite>An Li Ming, Special People Ministry volunteer, from fcbc.org.sg</cite></blockquote>
  <p class="morequote">{need("a newcomer's story, with their name and permission")}</p>
</div></section>

<section class="paths"><div class="wrap">
  <h2>Where should you start?</h2>
  <p class="psub">Choose the one that sounds most like you.</p>
  <div class="plist2">
    <a href="visit.html"><h3>I have never been to FCBC.</h3><p>Come for a weekend service. Here is everything you need to know.</p><span class="go">Plan your visit</span></a>
    <a href="next-steps.html#cell"><h3>I have visited and want to belong.</h3><p>Join a cell group near where you live, work or study.</p><span class="go">Find a cell group</span></a>
    {ext(m.RESPOND, '<h3>I have decided to follow Jesus.</h3><p>Tell us, so we can pray with you and help you take your next step.</p><span class="go">Fill in the I&#39;ve Responded form</span>')}
    {ext("https://fcbc.sg/volunteer", '<h3>I want to serve.</h3><p>Serve in GKidz, the Special People Ministry and more.</p><span class="go">Volunteer with us</span>')}
  </div>
</div></section>

<section class="lead-sec"><div class="wrap">
  <h2>Led by Senior Pastor Daniel Khong.</h2>
  <p class="psub">With Deputy Senior Pastor Serene Tang, since 2019. FCBC was founded in 1986 by Apostle Lawrence Khong and Rev Dr Nina Khong, now our Apostolic Overseers.</p>
  <p>{need("photo of Senior Pastor Daniel Khong and Deputy Senior Pastor Serene Tang")}</p>
  <div class="tlinks c">{more("about.html", "Meet our leaders")}</div>
</div></section>

<section class="hfaq"><div class="wrap narrow">
  <h2>Your questions, answered.</h2>
  <div class="faq">
    <details><summary>How long is a service?</summary><p>About two hours. There is live worship, a message from the Bible and a time of prayer at the end.</p></details>
    <details><summary>What do I do with my kids?</summary><p>Bring them to GKidz, for ages 18 months to 12 years. It runs during the Saturday 7.30pm and Sunday 10am services. Registration closes 5 minutes after the service starts.</p></details>
    <details><summary>I don't speak much English. Is there a service for me?</summary><p>Yes. Sunday 10am is Bilingual, in Mandarin and English. Saturday 2.30pm is in Hokkien. Both are at Touch Centre.</p></details>
    <details><summary>Can I watch online first?</summary><p>Yes. Watch a recent sermon on our <a class="inline" href="watch.html">Watch page</a> or on YouTube.</p></details>
  </div>
  <div class="tlinks c">{more("visit.html#faq", "More first-time questions")}</div>
</div></section>

<section class="final"><div class="wrap">
  <h2>We saved you a seat this weekend.</h2>
  <p class="psub">Come once and meet the FCBC family. Saturday 7.30pm or Sunday 10am at Touch Centre, 3 Marine Parade Central.</p>
  <div class="tlinks c">{cta("Plan your visit", "btn red")}{more("https://www.google.com/maps/dir/?api=1&destination=" + TC[4], "Get directions", True)}</div>
</div></section>'''


APPLE_CSS = r"""
/* ===== Apple-style layer ===== */
:root{--ink:#1d1d1f;--text:#1d1d1f;--mute:#6e6e73;--line:#d2d2d7;--cream:#f5f5f7;
--head:-apple-system,BlinkMacSystemFont,"SF Pro Display","Inter","Helvetica Neue",Arial,sans-serif;
--body:-apple-system,BlinkMacSystemFont,"SF Pro Text","Inter","Helvetica Neue",Arial,sans-serif}
body{font-size:17px;line-height:1.47;letter-spacing:-.022em;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-weight:600;letter-spacing:-.015em;line-height:1.08}
h2{max-width:none}
.wrap{width:min(980px,100% - 44px)}
/* bars */
.concept{background:#000;color:#a1a1a6;font-size:12px;padding:5px 16px}
.notice{background:var(--cream);font-size:14px;color:var(--ink);border:0;padding:12px 0}
/* translucent global nav */
.hdr{background:rgba(251,251,253,.8);-webkit-backdrop-filter:saturate(180%) blur(20px);backdrop-filter:saturate(180%) blur(20px);border-bottom:1px solid rgba(0,0,0,.08)}
.hrow{height:52px;width:min(1024px,100% - 44px)}
.brand{min-height:44px}.brand img{width:24px;height:auto}.brand b{font-family:var(--head);font-weight:700;font-size:19px}.brand small{display:none}
.nav{margin:0 auto;gap:0}
.nav a{font-size:13px;font-weight:400;color:rgba(29,29,31,.85);padding:14px 12px;border-radius:0;min-height:44px}
.nav a:hover{background:none;color:#000}
.nav a[aria-current]{text-decoration:none;color:#000;font-weight:600}
.btn{font-weight:400;font-size:17px;padding:11px 22px;min-height:44px;border-radius:980px;border:0}
.btn .ar{display:none}
.btn.sm{font-size:13px;padding:6px 14px;min-height:30px}
.btn.lg{font-size:17px;padding:12px 24px;min-height:48px}
.btn.line{border:1px solid var(--red-ink);color:var(--red-ink);background:none}.btn.line:hover{background:var(--red-ink);color:#fff}
.btn.white{background:#fff;color:var(--red-ink)}
.menu-btn{border:0;background:none;width:44px;height:44px}
.menu nav a{font-family:var(--head);font-weight:600;font-size:28px;border:0;padding:8px 0}
/* "›" links */
.more,.link{display:inline-flex;align-items:center;gap:2px;color:var(--red-ink);font-size:17px;font-weight:400;padding:10px 0;text-decoration:none}
.more:after,.link:after{content:"›";font-size:1.35em;line-height:.8;margin-left:4px;transition:transform .2s}
.more:hover,.link:hover{text-decoration:underline;text-underline-offset:3px}
.more:hover:after,.link:hover:after{transform:translateX(3px)}
.link .ar{display:none}
.link.light,.dark .more,.tile.dark .more{color:#2997ff}
.tile.red .more{color:#fff}
.tlinks{display:flex;flex-wrap:wrap;align-items:center;gap:8px 28px;margin-top:22px}
.tlinks.c,.c{justify-content:center}
.eyebrow{font-size:19px;font-weight:600;color:var(--red-ink);margin-bottom:8px}
.psub{font-size:21px;color:var(--mute);margin:14px auto 0;max-width:36em}
/* hero: black stage, centred copy, photo below */
.hero{display:block;min-height:0;background:#000;color:#f5f5f7;text-align:center;padding:56px 0 0;overflow:hidden}
.hero:after{display:none}
.hcopy{width:min(860px,100% - 44px);margin:0 auto;position:relative;z-index:2}
.hero h1{color:#f5f5f7;font-size:clamp(40px,6vw,80px);line-height:1.05;letter-spacing:-.025em;max-width:none}
.hero .eyebrow{color:#ff5466}
.hsub{font-size:clamp(21px,2.4vw,28px);color:#a1a1a6;margin-top:12px}
.hero .tlinks{justify-content:center}
.hero .more{color:#2997ff}
.hero-img{position:static;display:block;width:min(1440px,100%);height:clamp(320px,52vw,700px);margin:40px auto 0;object-fit:cover;object-position:68% 30%;
 -webkit-mask-image:linear-gradient(180deg,transparent 0,#000 18%);mask-image:linear-gradient(180deg,transparent 0,#000 18%)}
/* stats */
.stats{padding:96px 0;text-align:center}
.stats h2{font-size:clamp(32px,4.4vw,56px)}
.sgrid4{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;margin-top:56px}
.sgrid4 b{display:block;font-family:var(--head);font-weight:600;font-size:clamp(48px,6vw,72px);letter-spacing:-.03em;color:var(--red-ink);line-height:1}
.sgrid4 span{display:block;margin-top:10px;color:var(--mute);font-size:17px;max-width:16em;margin-left:auto;margin-right:auto}
/* service cards */
.times{background:var(--cream);padding:96px 0;text-align:center}
.times h2{font-size:clamp(32px,4.4vw,56px)}
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:48px;text-align:left}
.card{background:#fff;border-radius:18px;padding:28px 24px}
.card .day{font-size:14px;font-weight:600;color:var(--mute)}
.card b{display:block;font-family:var(--head);font-size:40px;font-weight:600;letter-spacing:-.03em;color:var(--ink);margin-top:4px}
.card h3{font-size:21px;margin-top:18px}
.card p{color:var(--mute);font-size:15px;margin-top:4px}
/* tile grid */
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:12px;background:#fff}
.tile{position:relative;border-radius:0;overflow:hidden;text-align:center;display:flex;flex-direction:column;min-height:620px;background:var(--cream)}
.tile.wide{grid-column:1/-1;min-height:680px}
.tile .tcopy{padding:56px 28px 28px;position:relative;z-index:2}
.tile h2{font-size:clamp(32px,3.6vw,48px)}
.tile p{font-size:clamp(19px,1.8vw,24px);color:var(--mute);margin:8px auto 0;max-width:24em}
.tile .tlinks{justify-content:center;margin-top:16px}
.tile img{margin-top:auto;width:100%;flex:1;min-height:300px;object-fit:cover}
.tile.wide img{max-height:520px;object-position:50% 30%}
.tile.dark{background:#000}.tile.dark h2{color:#f5f5f7}.tile.dark p{color:#a1a1a6}
.tile.forty{grid-column:1/-1;min-height:560px}
.tile.red{background:var(--red-ink)}.tile.red h2{color:#fff}.tile.red p{color:#fff}
.tile .big40{margin-top:auto;font-family:var(--head);font-weight:700;color:#fff;font-size:clamp(200px,24vw,320px);line-height:.78;letter-spacing:-.06em;padding-bottom:12px}
@media(min-width:761px){.tiles{padding:12px;gap:12px}.tile{border-radius:0}}
/* quote, leaders, final */
.quote-sec,.lead-sec{padding:96px 0;text-align:center}
.lead-sec{background:var(--cream)}
.quote-sec h2,.lead-sec h2,.final h2{font-size:clamp(32px,4.4vw,56px)}
.quote-sec blockquote{margin-top:32px}
.lead-sec p:not(.psub){margin-top:28px}
.final{padding:120px 0;text-align:center;background:#fff}
.needed{font-size:14px}
/* v4: one feeling (warmth), one idea (the FCBC heart) in three places, tap equivalents */
.hero{background:#0f0504}
.eyebrow{display:inline-flex;align-items:center;gap:8px}
.eyebrow:before,.final h2:before{content:"";display:block;background:url(img/heart.png) center/contain no-repeat}
.eyebrow:before{width:20px;height:19px}
.final h2:before{width:40px;height:38px;margin:0 auto 18px}
.yes{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin:40px auto 0;max-width:900px;text-align:left}
.yes li{position:relative;padding-left:26px;font-size:15px;color:var(--ink)}
.yes li:before{content:"";position:absolute;left:0;top:3px;width:16px;height:15px;background:url(img/heart.png) center/contain no-repeat}
.mrt{display:inline-flex;align-items:center;gap:6px;white-space:nowrap;color:var(--ink);font-weight:600}
.mrt span{background:#9D5B25;color:#fff;font-size:13px;font-weight:700;padding:2px 7px;border-radius:5px;letter-spacing:.02em}
.more:active,.link:active{opacity:.6}
.btn:active{transform:scale(.97);box-shadow:none}
.tile:active img{filter:brightness(.92)}
.chip:active,.faq summary:active{opacity:.7}
@media(max-width:760px){.yes{grid-template-columns:1fr;gap:12px;max-width:22em}.yes li{font-size:16px}}
/* copy-led sections */
.sgrid4 i{display:block;font-style:normal;font-size:13px;font-weight:600;color:var(--mute);margin-bottom:8px;letter-spacing:.04em}
.stats .psub{margin-top:12px}
.fit{padding:96px 0;background:var(--cream)}
.fit h2,.paths h2,.story h2,.hfaq h2{font-size:clamp(32px,4.4vw,56px);text-align:center}
.fitlist{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:48px}
.fitlist li{background:#fff;border-radius:18px;padding:28px 26px}
.fitlist span{font-size:13px;font-weight:600;color:var(--red-ink)}
.fitlist h3{font-size:22px;margin-top:10px}
.fitlist p{color:var(--mute);margin-top:8px}
.fitnote{text-align:center;margin-top:32px;font-size:19px}
.story{padding:96px 0;text-align:center}
.tl{list-style:none;max-width:680px;margin:48px auto 0;text-align:left;border-left:2px solid var(--line)}
.tl li{position:relative;padding:0 0 26px 28px}
.tl li:before{content:"";position:absolute;left:-7px;top:6px;width:12px;height:12px;border-radius:50%;background:var(--red-ink)}
.tl b{font-family:var(--head);font-size:21px;font-weight:600;color:var(--ink)}
.tl p{color:var(--mute);margin-top:2px}
.mission{max-width:680px;margin:40px auto 0;background:var(--red-ink);color:#fff;border-radius:18px;padding:32px 28px}
.mission h3{color:#fff;font-size:21px}
.mission p{margin-top:12px;font-family:var(--head);font-weight:600;font-size:clamp(24px,3vw,32px);line-height:1.3}
.quote-sec blockquote.real{max-width:760px;margin:32px auto 0;font-family:var(--head);font-size:clamp(20px,2.2vw,26px);line-height:1.4;color:var(--ink);font-weight:500}
.real cite{display:block;font:400 15px var(--body);color:var(--mute);margin-top:18px;font-style:normal}
.morequote{margin-top:28px}
.paths{padding:96px 0;background:var(--cream);text-align:center}
.plist2{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:44px;text-align:left}
.plist2 a{display:block;background:#fff;border-radius:18px;padding:28px 26px;transition:transform .2s,box-shadow .2s}
.plist2 a:hover{transform:translateY(-3px);box-shadow:0 10px 30px rgba(0,0,0,.08)}
.plist2 a:active{transform:scale(.98)}
.plist2 h3{font-size:22px}
.plist2 p{color:var(--mute);margin-top:6px}
.plist2 .go{display:inline-block;margin-top:14px;color:var(--red-ink)}
.plist2 .go:after{content:" ›";font-size:1.3em}
.hfaq{padding:96px 0}
.hfaq .tlinks{margin-top:20px}
@media(max-width:760px){.fit,.story,.paths,.hfaq{padding:64px 0}.fitlist,.plist2{grid-template-columns:1fr;gap:12px}.fitlist{margin-top:32px}.sgrid4 b{font-size:44px}}
/* inner pages */
.phead{padding:72px 0 0;border:0;text-align:center}
.phin{grid-template-columns:1fr;gap:40px}
.phead h1{font-size:clamp(40px,5.6vw,72px);letter-spacing:-.025em;font-weight:600}
.phead .lead{margin:16px auto 0;font-size:clamp(19px,2vw,24px)}
.phimg{border-radius:28px;aspect-ratio:21/9;max-height:460px}
.sec{padding:96px 0}
.tint{background:var(--cream)}
.dark{background:#000;color:#a1a1a6}
.rimg{border-radius:28px}
.tlist{border-top:1px solid var(--line)}
.tlist .t,.tlist b,.mlist b,.timeline b,.stepno,.faq summary{font-weight:600}
.hsteps li:before{background:var(--red-ink);font-weight:600}
.mlist{border-top:1px solid var(--line)}
.mlist a:hover{background:none;padding-left:0;padding-right:0}
.loc{border-top:1px solid var(--line)}
.map,.phimg,.sthumb{border-radius:18px}
.faq{border-top:1px solid var(--line)}
.faq summary{font-size:19px}
.forty{background:var(--red-ink)}
.big40{font-weight:700}
.verse,.quote{font-weight:600;border-left-width:4px}
.chip{border-radius:980px;font-weight:400}
.chip[aria-pressed=true]{background:var(--ink)}
.timeline li{border-top:1px solid var(--line)}
/* footer, Apple style */
.ftr{background:var(--cream);color:var(--mute);font-size:12px;padding:40px 0 24px}
.ftr .wrap{width:min(980px,100% - 44px)}
.fgrid{border-bottom:1px solid var(--line);padding-bottom:28px}
.ftr h2{font:600 12px var(--body);letter-spacing:0;text-transform:none;color:var(--ink)}
.ftr .fgrid a:not(.brand){color:#424245;padding:5px 0;font-size:12px}
.ftr a:hover{color:var(--ink);text-decoration:underline}
.brand.light{color:var(--ink)}
.fbrand p{color:var(--mute);font-size:12px}
.soc a{border-color:var(--line);color:var(--ink) !important;padding:6px 14px !important;font-size:12px}
.fbot{border:0;margin-top:0;padding-top:16px;font-size:12px;color:var(--mute)}
.fbot a{color:#424245}
.dock .btn{box-shadow:0 8px 30px rgba(0,0,0,.2)}
@media(max-width:1080px){.cards{grid-template-columns:1fr 1fr}.sgrid4{grid-template-columns:1fr 1fr;row-gap:44px}.hcta{margin-left:auto}}
@media(max-width:760px){
 .hrow{height:48px}
 .hero{padding-top:44px}
 .hero h1{font-size:40px}.hsub{font-size:21px}
 .hero .tlinks .btn{flex:none}
 .hero-img{height:420px;margin-top:28px;object-position:66% 20%}
 .stats,.times,.quote-sec,.lead-sec,.sec{padding:64px 0}.final{padding:80px 0}
 .psub{font-size:19px}
 .cards{grid-template-columns:1fr 1fr;gap:10px}.card{padding:20px 16px}.card b{font-size:30px}.card h3{font-size:19px;margin-top:10px}
 .tiles{grid-template-columns:1fr;padding:0;gap:12px}
 .tile,.tile.wide{min-height:560px}
 .tile .tcopy{padding:44px 22px 20px}
 .tile img{min-height:260px}
 .tlinks .btn{flex:none}
 .row-actions .btn{flex:none}
 .phead{padding-top:48px}.phimg{border-radius:18px;aspect-ratio:4/3}
 .rimg{border-radius:18px}
}
@media(max-width:360px){.cards{grid-template-columns:1fr}}
"""


def run():
    m.CSS = m.CSS + APPLE_CSS
    needed = m.build()
    m.page("index.html", "Home", HOME)
    for f in m.OUT.glob("*.html"):  # one font family only (Inter as fallback for non-Apple devices)
        f.write_text(f.read_text().replace("family=Archivo:wght@700;900&family=Inter:wght@400;600;700", "family=Inter:wght@400;600;700"))
    return sorted(set(needed + m.NEEDED))


if __name__ == "__main__":
    print("NEEDED:", *run(), sep="\n - ")
