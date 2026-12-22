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
    <p class="eyebrow">FCBC, Marine Parade and Suntec</p>
    <h1>Find your church family this weekend.</h1>
    <p class="hsub">Saturday 7.30pm or Sunday 10am. With classes for kids.</p>
    <div class="tlinks">{cta("Plan your visit", "btn red")}{more("watch.html", "Watch a sermon")}</div>
  </div>
  {img("worship-hands.jpg", "A worship leader sings with her hand raised during a service", "hero-img", ' fetchpriority="high"')}
</section>

<section class="stats" aria-labelledby="st"><div class="wrap">
  <h2 id="st">A church in Singapore since 1986.</h2>
  <div class="sgrid4">
    <div><b>40</b><span>years of FCBC</span></div>
    <div><b>5</b><span>congregations, in English, Chinese and Hokkien, plus youth and kids</span></div>
    <div><b>3</b><span>locations: Marine Parade, Suntec and Bukit Merah</span></div>
    <div><b>200+</b><span>volunteers in our worship ministry</span></div>
  </div>
</div></section>

<section class="times" id="times"><div class="wrap">
  <h2>Pick your service.</h2>
  <p class="psub">All four meet at Touch Centre, 3 Marine Parade Central. Nearest MRT: <span class="mrt"><span>TE26</span>Marine Parade</span></p>
  <div class="cards">
    <div class="card"><span class="day">Saturday</span><b>7.30pm</b><h3>English</h3><p>Kids' classes available</p></div>
    <div class="card"><span class="day">Sunday</span><b>10am</b><h3>Bilingual</h3><p>Mandarin and English. Kids' classes available</p></div>
    <div class="card"><span class="day">Saturday</span><b>5pm</b><h3>Youth</h3><p>Ages 13 to 19</p></div>
    <div class="card"><span class="day">Saturday</span><b>2.30pm</b><h3>Hokkien</h3><p>For Hokkien speakers</p></div>
  </div>
  <div class="tlinks c">{cta("Plan your visit", "btn red")}{more("visit.html#locations", "Suntec and Bukit Merah times")}</div>
  <ul class="yes" aria-label="Good to know">
    <li>Kids' classes run during the 7.30pm and 10am services</li>
    <li>Services in English, Mandarin, Hokkien and for youth</li>
    <li>Doors open 20 to 30 minutes before each service</li>
    <li>A short walk from Marine Parade MRT</li>
  </ul>
</div></section>

<section class="tiles" aria-label="More at FCBC">
  {tile("light wide", "Your first visit.", "About two hours. Arrive 20 minutes early and our welcome team will show you around.",
        cta("Plan your visit", "btn red") + more("visit.html#faq", "First-time questions"),
        img("hosts-screen.jpg", "Two service hosts welcome the congregation on stage"))}
  {tile("dark", "A Son is Given.", "Our Christmas series on Isaiah 9:6.",
        more("https://www.youtube.com/watch?v=lSddDPRNCd8", "Watch the latest", True) + more("watch.html", "All sermons"),
        img("yt_lSddDPRNCd8.jpg", "A Son is Given sermon series artwork"))}
  {tile("light", "GKidz.", "Classes from 18 months to 12 years, during the Saturday 7.30pm and Sunday 10am services.",
        more("visit.html#gkidz", "See kids' classes"), img("dsc_8218.jpg", "Children and leaders at a GKidz event"))}
  {tile("light", "Youth.", "Saturdays at 5pm, for ages 13 to 19.",
        more("ministries.html#youth", "Meet FCBC Youth"), img("dscf0487.jpg", "Young people worshipping at a youth service"))}
  {tile("dark", "Belong in a cell group.", "A few people who meet each week to pray, read the Bible and look out for each other.",
        more("next-steps.html#cell", "How to join"), img("dscf6981.jpg", "Young people in a cell group smiling together"))}
  {tile("red forty", "40 years of God's faithfulness.", "1986 to 2026. Faithful then, faithful now.",
        more("https://www.youtube.com/watch?v=oPZT3lWGhOE", "Watch the anniversary service", True), '<div class="big40" aria-hidden="true">40</div>')}
</section>

<section class="quote-sec"><div class="wrap">
  <h2>What people say about FCBC.</h2>
  <blockquote>{need("a short story from a member or newcomer, with their name and permission")}</blockquote>
</div></section>

<section class="lead-sec"><div class="wrap">
  <h2>Led by Senior Pastor Daniel Khong.</h2>
  <p class="psub">With Deputy Senior Pastor Serene Tang, since 2019. FCBC was founded in 1986 by Apostle Lawrence Khong and Rev Dr Nina Khong.</p>
  <p>{need("photo of Senior Pastor Daniel Khong and Deputy Senior Pastor Serene Tang")}</p>
  <div class="tlinks c">{more("about.html", "About FCBC")}</div>
</div></section>

<section class="final"><div class="wrap">
  <h2>We saved you a seat.</h2>
  <p class="psub">Saturday 7.30pm or Sunday 10am at Touch Centre, 3 Marine Parade Central. We would love to meet you.</p>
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
