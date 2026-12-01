"""Generate concept homepage mockups for church outreach (version 2).

Each mockup is one HTML file plus an img/ folder of the church's own photos, taken
from its current website. Facts come from each church's website or its denomination
directory (checked 26 Nov - 1 Dec 2026). Anything not confirmed shows a yellow
"to confirm" tag. Where a church has no usable photos, the page shows a framed
photo space instead, since good photography is part of the offer.

Run: python3 build_mockups.py
"""
import html
from pathlib import Path

OUT = Path(__file__).parent / "mockups"
TBC = '<span class="tbc">to confirm</span>'

CHURCHES = [
    {
        "slug": "church-arise",
        "name": "Church Arise",
        "denom": "Independent church",
        "accent": "#9f3a1c", "deep": "#3b1a10", "tint": "#f7ece6",
        "headline": "Arise, shine. <br>There is a place for you here.",
        "sub": "A church family on Henderson Road, building communities to transform communities.",
        "times_line": "Sunday Celebration Service " + TBC,
        "verse": ("Arise, shine, for your light has come, and the glory of the LORD rises upon you.", "Isaiah 60:1 (NIV)"),
        "photos": {},
        "welcome": {
            "title": "Love God. Love His Word. Love your neighbour.",
            "text": "Whether you have followed Jesus for years or are simply curious, you are welcome at Church Arise. Come as you are, worship with us, and find a community where every age has a place, from Kids Arise! to our international ministry.",
            "by": "From the pastoral team " + TBC,
        },
        "services": [("Sunday", TBC, "Celebration Service"), ("Sunday", TBC, "Kids Arise! (children)"), ("Weekly", TBC, "Connect Groups")],
        "events": [
            ("Dec", "", "Christmas at Church Arise", "Christmas services and celebrations " + TBC),
            ("Weekly", "", "Connect Groups", "Grow in faith and friendship in a small group during the week."),
            ("Online", "", "Messages", "Catch up on recent sermons."),
        ],
        "ministries": [("Kids Arise!", "Children's ministry"), ("Youth &amp; Young Adults", "For students and young working adults"), ("Family Life", "Strengthening marriages and families"), ("International Ministry", "A home for those far from home"), ("Worship", "Serve in music and the arts"), ("Connect Groups", "Small groups across Singapore")],
        "address": "203 Henderson Road, #06-05, Singapore 159546",
        "getting_here": "Buses along Jalan Bukit Merah: 5, 14, 131, 147, 167, 175, 196, 197, 275, 855, 961. Along Henderson Road: 57, 145, 175, 176, 272, 273.",
        "phone": "8918 6566", "email": "Email " + TBC,
        "socials": "Facebook group · Instagram " + TBC,
    },
    {
        "slug": "risen-christian-assembly",
        "name": "Risen Christian Assembly",
        "denom": "Assemblies of God",
        "accent": "#8a6d1f", "deep": "#1c1a14", "tint": "#f5f0e2",
        "headline": "He is risen. <br>Come and experience His presence.",
        "sub": "Sunday worship in English and Mandarin, in person and online.",
        "times_line": "Sundays 10am · English &amp; Mandarin",
        "verse": ("He is not here; he has risen, just as he said.", "Matthew 28:6 (NIV)"),
        "photos": {"hero": "hero.jpg", "hero_style": "split", "pastor": "pastor.jpg", "gallery": ["g1.jpg", "g2.jpg"]},
        "welcome": {
            "title": "A word of welcome",
            "text": "Risen Christian Assembly was started so that people would come to Christ and grow in their faith. Whoever you are and wherever you are on your journey, there is a seat for you on Sunday, and a family that would love to know you.",
            "by": "Pastor Sabrina Chow, Senior Pastor",
            "note": "Sample message to write together with the pastor",
        },
        "services": [("Sunday", "10:00 AM", "English Service (Mandarin at the same time)"), ("Thursday", "8:00 PM", "Holy Spirit Night"), ("1st &amp; 3rd Fri", "8:00 PM", "Small Groups")],
        "events": [
            ("Sun", "", "Watch online", "Sunday service streams online, available until 3pm."),
            ("Thu", "", "Holy Spirit Night", "Every Thursday at 8pm. Experience God through corporate prayer."),
            ("Fri", "", "Small Groups", "1st and 3rd Friday, 8pm. Share, pray and grow together."),
        ],
        "ministries": [("PeaceKidZ", "Babies 0 to 12 months"), ("JoyKidZ", "Toddlers and pre-schoolers"), ("PowerKidZ", "Children's church"), ("Youth On Fire", "Ages 13 to 20"), ("Small Groups", "Authentic community life"), ("Ministry Expressions", "Welcome, food &amp; fellowship, and more")],
        "address": "Worship venue " + TBC + " Call 9862 7370 for directions.",
        "getting_here": "Nearest MRT and parking " + TBC,
        "phone": "9862 7370", "email": "admin@risen.sg",
        "socials": "Facebook · YouTube " + TBC,
    },
    {
        "slug": "harvest-force",
        "name": "The Harvest Force",
        "denom": "Assemblies of God",
        "accent": "#8c5a12", "deep": "#2a1c08", "tint": "#f6eedd",
        "headline": "Grow in Christ. <br>Glow with Christ. Go for Christ.",
        "sub": "A community on Henderson Road, growing in covenant relationships with God and one another since May 1996.",
        "times_line": "Sundays 10am · English",
        "verse": ("The harvest is plentiful but the workers are few. Ask the Lord of the harvest, therefore, to send out workers into his harvest field.", "Matthew 9:37&ndash;38 (NIV)"),
        "photos": {},
        "welcome": {
            "title": "Thirty years of God's faithfulness",
            "text": "Since 1996, The Harvest Force has been a community of believers empowered to fulfil the Great Commission. We would love to welcome you on Sunday, and to walk with you as you grow in Christ.",
            "by": "Rev Bernadette Fan, Senior Pastor " + TBC,
            "note": "Sample message to write together with the pastor",
        },
        "services": [("Sunday", "10:00 AM", "English Service"), ("Sunday", "10:00 AM", "Royal Rangers (children &amp; youth)"), ("Thursday", "7:30 PM", "Power Night"), ("Saturday", "2:00 PM", "Mandarin Service")],
        "events": [
            ("Dec", "", "Christmas services", "Christmas celebrations " + TBC),
            ("Thu", "", "Power Night", "Every Thursday, 7:30 to 9pm."),
            ("Sun", "", "This week's sermon", "Listen again to Sunday's message."),
        ],
        "ministries": [("Royal Rangers", "Children &amp; youth, Sundays 10am"), ("Power Night", "Prayer and worship, Thursdays"), ("Mandarin Service", "Saturdays 2pm"), ("Cell groups", TBC), ("Missions", TBC), ("Worship", "Serve in music")],
        "address": "203B Henderson Road, #04-06 (Wing B), Singapore 159546",
        "getting_here": "Nearest MRT and parking " + TBC,
        "phone": TBC, "email": "admin@harvestforce.org",
        "socials": "Facebook " + TBC,
    },
    {
        "slug": "harvester-community-church",
        "name": "Harvester Community Church",
        "denom": "Assemblies of God",
        "accent": "#2c4a7a", "deep": "#121b2b", "tint": "#e8edf5",
        "headline": "Imperfect people. <br>A good God. A family for you.",
        "sub": "A multicultural church family in Geylang with English, Chinese, Hokkien, Indonesian and Filipino fellowships.",
        "times_line": "Sunday services " + TBC,
        "verse": ("Open your eyes and look at the fields! They are ripe for harvest.", "John 4:35 (NIV)"),
        "photos": {"hero": "hero.jpg", "pastor": "pastor.jpg", "gallery": ["g1.jpg"]},
        "welcome": {
            "title": "You are welcome here",
            "text": "Our church started with a small group of people who discovered the love of God and wanted to share it with the community around us. When you visit, you will meet people from all walks of life. We are imperfect people, but we have a good God.",
            "by": "Rev Bernard Foo, Senior Pastor " + TBC,
            "note": "Adapted from the church's I'm New page",
        },
        "services": [("Sunday", TBC, "English Service"), ("Sunday", TBC, "Chinese &amp; Hokkien Ministry"), ("Weekly", TBC, "Indonesian &amp; Filipino Fellowships")],
        "events": [
            ("7&ndash;9", "Dec", "Adults Camp", "Year-end camp for adults. Register soon."),
            ("14&ndash;17", "Dec", "Youth Camp", "Year-end camp for youth."),
            ("Sun", "", "I'm new", "Find a cell group that fits your life stage."),
        ],
        "ministries": [("Children", "Sunday school and more"), ("W.A.D Youth", "Youth ministry"), ("Family", "Strengthening families"), ("More Than Rubies", "Women's ministry"), ("Indonesian &amp; Filipino", "Fellowships in your language"), ("Missions", "Missions trail and exposure trips")],
        "address": "165 Sims Avenue, Singapore 387606 " + TBC,
        "getting_here": "Nearest MRT and parking " + TBC,
        "phone": "6453 9293", "email": "admin@harvester.org.sg",
        "socials": "Facebook · Instagram",
    },
    {
        "slug": "bethany-christian-centre",
        "name": "Bethany Christian Centre",
        "denom": "Assemblies of God",
        "accent": "#5b3b8c", "deep": "#1d1430", "tint": "#efe9f7",
        "headline": "Love came down. <br>Celebrate Christmas with us.",
        "sub": "A Pentecostal charismatic church in Serangoon, a family from the young to the golden years.",
        "times_line": "Sundays 10:30am · English &amp; Chinese",
        "verse": ("For the LORD is good and his love endures forever; his faithfulness continues through all generations.", "Psalm 100:5 (NIV)"),
        "photos": {"hero": "hero.jpg", "building": "building.jpg", "welcome_photo": "g4.jpg", "gallery": ["g1.jpg", "g2.jpg", "g3.jpg"], "history": [("h1.jpg", "1987: our first home, a warehouse above a petrol kiosk in Hougang"), ("h2.jpg", "1992: 167 Yio Chu Kang Road is dedicated")]},
        "welcome": {
            "title": "From a petrol kiosk to 167",
            "text": "In July 1987 Bethany began with a handful of people in a warehouse above a petrol kiosk. By God's grace we found our home at 167 Yio Chu Kang Road, and today we are a family of every generation. We would love to welcome you.",
            "by": "Rev Ruth Chng, Senior Pastor " + TBC,
            "note": "Sample message to write together with the pastor",
        },
        "services": [("Sunday", "10:30 AM", "English Service"), ("Sunday", "10:30 AM", "Chinese Service"), ("Sunday", "10:30 AM", "Royal Rangers")],
        "events": [
            ("20", "Dec", "Love Came Down", "Christmas service, 10:30am. Bring a friend."),
            ("2nd &amp; 4th", "week", "Care Groups", "Ang Mo Kio, Bishan, Sengkang, Serangoon and Yio Chu Kang."),
            ("Sun", "", "New to Bethany?", "Find something for every age."),
        ],
        "ministries": [("Royal Rangers", "Children &amp; youth"), ("Care Groups", "In 5 neighbourhoods"), ("English Service", "Sundays 10:30am"), ("Chinese Service", "Sundays 10:30am"), ("Golden years", TBC), ("Missions", TBC)],
        "address": "167 Yio Chu Kang Road, Singapore 545620",
        "getting_here": "Nearest MRT and parking " + TBC,
        "phone": "6285 7151", "email": "admin@bethany.sg",
        "socials": "Facebook",
    },
    {
        "slug": "hakka-mc",
        "name": "Hakka Methodist Church",
        "denom": "The Methodist Church in Singapore",
        "accent": "#8e2b20", "deep": "#25120f", "tint": "#f5e8e4",
        "headline": "Holding up the cross of Christ <br>on Evelyn Road since 1966.",
        "sub": "A church family worshipping in Hakka, Mandarin and English.",
        "times_line": "Sundays 11am English · 9am Mandarin · Sat 5pm Hakka",
        "verse": ("And I, when I am lifted up from the earth, will draw all people to myself.", "John 12:32 (NIV)"),
        "photos": {"hero": "building.jpg", "hero_style": "split", "building": "building.jpg"},
        "welcome": {
            "title": "The cross on Evelyn Road",
            "text": "In 1966, two RAF helicopters helped raise a thousand-pound aluminium cross above our church. It still stands as a sign of why we gather: to hold up the cross of Christ and draw all people to Jesus. You are welcome to join us.",
            "by": "From the pastoral team " + TBC,
            "note": "Story from the church's denomination profile",
        },
        "services": [("Saturday", "5:00 PM", "Hakka Service"), ("Sunday", "9:00 AM", "Mandarin Service"), ("Sunday", "11:00 AM", "English Service")],
        "events": [
            ("Dec", "", "Christmas at Hakka MC", "Christmas services " + TBC),
            ("Sat", "", "Livestream", "Saturday Hakka service streams live."),
            ("75+", "years", "Our story", "Watch the anniversary documentary."),
        ],
        "ministries": [("Sunday School", "For children"), ("Youth", "Youth service " + TBC), ("Discipleship &amp; Nurture", "Grow in faith"), ("Missions", "Here and beyond"), ("Social Concerns", "Serving our neighbours"), ("Worship &amp; Music", "Serve in worship")],
        "address": "1B Evelyn Road, Singapore 309298",
        "getting_here": "Nearest MRT and parking " + TBC,
        "phone": "6256 2225", "email": "admin@hakkamc.org.sg",
        "socials": "Facebook · YouTube",
    },
    {
        "slug": "bedok-mc",
        "name": "Bedok Methodist Church",
        "denom": "The Methodist Church in Singapore",
        "accent": "#1f6b8a", "deep": "#0f2530", "tint": "#e4f0f5",
        "headline": "Generations blessed, <br>generations sent.",
        "sub": "Celebrating 80 years of God's faithfulness in the East.",
        "times_line": "Sundays 8:30am &amp; 11am English · 11am Chinese",
        "verse": ("One generation commends your works to another; they tell of your mighty acts.", "Psalm 145:4 (NIV)"),
        "photos": {"hero": "hero.jpg", "building": "building.jpg", "welcome_photo": "g5.jpg", "gallery": ["g1.jpg", "g6.jpg", "g2.jpg", "g3.jpg", "g4.jpg"]},
        "welcome": {
            "title": "80 years in Bedok",
            "text": "For 80 years God has been faithful to this church family. As we celebrate, we want every generation, from our kindergarten children to our seniors, to know His love and share it with our community. Come and worship with us.",
            "by": "Rev Dr Aaron Tay, Pastor-in-charge " + TBC,
            "note": "Sample message to write together with the pastor",
        },
        "services": [("Sunday", "8:30 AM", "English (Traditional)"), ("Sunday", "11:00 AM", "English (Contemporary)"), ("Sunday", "11:00 AM", "Chinese Service")],
        "events": [
            ("12", "Dec", "Christmas Hi Tea: Love Above All", "Saturday 2 to 4:30pm, BMC Sanctuary."),
            ("Dec", "", "A Christmas celebration for every generation", "Date and details " + TBC),
            ("80", "years", "BMC80", "Generations blessed, generations sent."),
        ],
        "ministries": [("Disciple Groups", "Grow together"), ("Children", "Sunday school"), ("Youth", "For students"), ("Online Services", "Worship from home"), ("Kindergarten", "Bedok Methodist Kindergarten"), ("80 Acts of Love", "Serving our neighbours")],
        "address": "86 Bedok Road, Singapore 469371",
        "getting_here": "Nearest MRT and parking " + TBC,
        "phone": "6448 4215", "email": "office@bmc.org.sg",
        "socials": "Facebook · Instagram · YouTube",
    },
]

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Source+Sans+3:wght@400;600&display=swap">'

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
:root{--a:ACCENT;--deep:DEEP;--tint:TINT;--ink:#221f1c;--mute:#615b55;--line:#e6e1da;--paper:#ffffff;
--serif:"Cormorant Garamond",Georgia,"Times New Roman",serif;--sans:"Source Sans 3",-apple-system,"Segoe UI",Roboto,sans-serif}
body{font-family:var(--sans);color:var(--ink);background:var(--paper);line-height:1.6;font-size:17px}
a{color:inherit;text-decoration:none}
img{display:block;max-width:100%}
.wrap{max-width:1120px;margin:0 auto;padding:0 24px}
.concept{background:#f3efe8;color:#6a5f52;font-size:12px;text-align:center;padding:5px 12px;letter-spacing:.02em}
.top{position:relative}
header{position:absolute;left:0;right:0;top:0;z-index:5;color:#fff}
header .wrap{display:flex;align-items:center;justify-content:space-between;height:78px;gap:20px}
.brand{display:flex;align-items:center;gap:12px;font-family:var(--serif);font-weight:700;font-size:23px;line-height:1.1}
.brand svg{flex:none}
.brand small{display:block;font-family:var(--sans);font-weight:400;font-size:12px;letter-spacing:.08em;text-transform:uppercase;opacity:.8}
nav{display:flex;gap:26px;font-size:15px}
nav a{opacity:.9}
.btn{display:inline-block;white-space:nowrap;border:1.5px solid currentColor;padding:10px 20px;border-radius:3px;font-weight:600;font-size:14px;letter-spacing:.04em;text-transform:uppercase}
.btn.fill{background:var(--a);border-color:var(--a);color:#fff}
.hero{position:relative;min-height:600px;display:flex;align-items:flex-end;color:#fff;background:var(--deep);overflow:hidden}
.hero .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.5) 0%,rgba(0,0,0,.15) 35%,rgba(0,0,0,.75) 100%)}
.hero .wrap{position:relative;z-index:2;padding-bottom:64px;padding-top:140px;width:100%}
.hero h1{font-family:var(--serif);font-weight:600;font-size:64px;line-height:1.04;max-width:780px;letter-spacing:-.01em}
.hero h1,.hero p{text-shadow:0 2px 18px rgba(0,0,0,.45)}
.hero p{font-size:19px;max-width:560px;margin-top:16px;opacity:.95}
.hero .ctas{display:flex;gap:12px;margin-top:28px;flex-wrap:wrap}
.hero .btn.fill{background:#fff;color:var(--deep);border-color:#fff}
.hero.split{align-items:stretch;min-height:620px}
.hero.split:after{display:none}
.hero.split .wrap{display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:center;padding-top:120px;padding-bottom:56px}
.hero.split .photo{height:460px;border-radius:2px;overflow:hidden}
.hero.split .photo img{width:100%;height:100%;object-fit:cover}
.hero.plain:after{background:radial-gradient(circle at 80% 30%,rgba(255,255,255,.08),transparent 60%)}
.hero.plain .crossart{position:absolute;right:8%;top:50%;transform:translateY(-50%);opacity:.14;z-index:1}
.timesbar{background:var(--deep);color:#fff;border-top:1px solid rgba(255,255,255,.12)}
.timesbar .wrap{display:flex;justify-content:space-between;align-items:center;gap:8px 16px;padding-top:16px;padding-bottom:16px;flex-wrap:wrap;font-size:15px}
.timesbar b{font-weight:600}
.timesbar a{text-decoration:underline;text-underline-offset:3px}
section{padding:88px 0}
.eyebrow{font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:var(--a);font-weight:600}
h2{font-family:var(--serif);font-weight:600;font-size:44px;line-height:1.1;margin-top:8px}
.verse{background:var(--tint);text-align:center}
.verse .wrap{max-width:820px}
.verse blockquote{font-family:var(--serif);font-style:italic;font-weight:500;font-size:34px;line-height:1.3;color:var(--deep)}
.verse cite{display:block;margin-top:18px;font-style:normal;font-size:14px;letter-spacing:.14em;text-transform:uppercase;color:var(--a);font-weight:600}
.verse .orn{display:flex;justify-content:center;margin-bottom:22px;color:var(--a)}
.welcome .wrap{display:grid;grid-template-columns:.9fr 1.1fr;gap:64px;align-items:center}
.welcome .portrait{aspect-ratio:4/5;overflow:hidden;border-radius:2px;background:var(--tint)}
.welcome .portrait.wide{aspect-ratio:4/3}
.welcome .portrait img{width:100%;height:100%;object-fit:cover}
.welcome p.body{font-size:19px;margin-top:18px;color:#3b3631}
.welcome .sig{margin-top:22px;font-family:var(--serif);font-size:22px;font-style:italic;color:var(--deep)}
.welcome .note{font-size:12.5px;color:var(--mute);margin-top:6px}
.slot{display:flex;align-items:center;justify-content:center;text-align:center;width:100%;height:100%;background:var(--tint);border:1.5px dashed color-mix(in srgb,var(--a) 45%,#fff);color:color-mix(in srgb,var(--a) 75%,#000);font-size:14px;padding:20px}
.slot span{max-width:260px}
.slot svg{display:block;margin:0 auto 10px;opacity:.6}
.services{background:#faf9f7;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.svc{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:0 24px;margin-top:36px;border-top:1px solid var(--line)}
.svc div div{padding:0}
.svc > div{padding:22px 0;border-bottom:1px solid var(--line)}
.svc .day{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--mute)}
.svc .time{font-family:var(--serif);font-size:34px;font-weight:600;color:var(--deep);line-height:1.2}
.svc .name{font-weight:600}
.events .grid{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin-top:36px}
.ev{border-top:3px solid var(--a);padding-top:18px}
.ev .date{font-family:var(--serif);font-size:40px;font-weight:600;line-height:1;color:var(--deep)}
.ev .date small{font-family:var(--sans);font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--a);margin-left:6px;font-weight:600}
.ev h3{font-family:var(--serif);font-size:26px;font-weight:600;margin-top:10px;line-height:1.15}
.ev p{color:var(--mute);margin-top:6px;font-size:16px}
.gallery{padding-top:0}
.mosaic{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:210px;gap:10px;margin-top:32px}
.mosaic > *{overflow:hidden;border-radius:2px}
.mosaic img{width:100%;height:100%;object-fit:cover}
.mosaic .big{grid-column:span 2;grid-row:span 2}
.history{padding-top:0}
.history .row{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:32px}
.history figure img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:2px}
.history figcaption{font-family:var(--serif);font-style:italic;font-size:20px;margin-top:10px;color:var(--deep)}
.mins{padding-top:0}
.mins .grid{display:grid;grid-template-columns:repeat(3,1fr);gap:0 40px;margin-top:28px}
.mins .grid div{padding:18px 0;border-bottom:1px solid var(--line)}
.mins b{font-family:var(--serif);font-size:24px;font-weight:600;display:block;color:var(--deep)}
.mins span{color:var(--mute);font-size:15.5px}
.visit{background:var(--deep);color:#fff}
.visit .wrap{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.visit h2{color:#fff}
.visit .eyebrow{color:color-mix(in srgb,var(--a) 40%,#fff)}
.visit dl{margin-top:24px;display:grid;gap:16px}
.visit dt{font-size:13px;letter-spacing:.12em;text-transform:uppercase;opacity:.7}
.visit dd{font-size:18px}
.visit .pic{aspect-ratio:4/3;overflow:hidden;border-radius:2px}
.visit .pic img{width:100%;height:100%;object-fit:cover}
.visit .slot{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.35);color:#fff}
.visit .btn{margin-top:26px}
.give .wrap{display:flex;justify-content:space-between;align-items:center;gap:32px;flex-wrap:wrap}
.give p{color:var(--mute);margin-top:8px;max-width:560px}
footer{background:#161412;color:#bdb6ad;padding:56px 0;font-size:15px}
footer .wrap{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:32px}
footer b{color:#fff;display:block;margin-bottom:8px;font-family:var(--serif);font-size:20px;font-weight:600}
.tbc{display:inline-block;font-family:var(--sans);font-style:normal;font-size:11px;font-weight:700;background:#ffe9a8;color:#6b4e00;padding:1px 7px;border-radius:4px;vertical-align:middle;letter-spacing:.02em;text-transform:none;line-height:1.5}
@media(max-width:860px){
 body{font-size:16px}
 nav,header .btn{display:none}
 header .wrap{height:68px}
 .brand{font-size:19px}
 .hero{min-height:540px}
 .hero h1{font-size:40px}
 .hero h1 br{display:none}
 .hero:not(.split):not(.plain):after{background:linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,.45) 40%,rgba(0,0,0,.8) 100%)}
 .hero.split .wrap,.welcome .wrap,.visit .wrap,footer .wrap{grid-template-columns:1fr}
 .hero.split .photo{height:300px}
 .events .grid,.mins .grid,.history .row{grid-template-columns:1fr}
 .mosaic{grid-template-columns:1fr 1fr;grid-auto-rows:150px}
 h2{font-size:34px}
 .verse blockquote{font-size:26px}
 section{padding:64px 0}
 .welcome .portrait{max-width:340px}
}
"""

CROSS = '<svg width="{s}" height="{h}" viewBox="0 0 24 34" fill="none" stroke="currentColor" stroke-width="{w}" aria-hidden="true"><path d="M12 2v30M4 11h16"/></svg>'
CAMERA = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg>'


def slot(text):
    return f'<div class="slot"><span>{CAMERA}{text}</span></div>'


def img(f, alt):
    return f'<img src="img/{f}" alt="{html.escape(alt)}" loading="lazy">'


def page(c):
    ph, n, w = c["photos"], c["name"], c["welcome"]
    css = CSS.replace("ACCENT", c["accent"]).replace("DEEP", c["deep"]).replace("TINT", c["tint"])

    ctas = '<div class="ctas"><a class="btn fill" href="#visit">Plan your visit</a><a class="btn" href="#services">Service times</a></div>'
    words = f'<h1>{c["headline"]}</h1><p>{c["sub"]}</p>{ctas}'
    if ph.get("hero") and ph.get("hero_style") == "split":
        hero = f'<div class="hero split"><div class="wrap"><div>{words}</div><div class="photo">{img(ph["hero"], n + " worship")}</div></div></div>'
    elif ph.get("hero"):
        hero = f'<div class="hero"><img class="bg" src="img/{ph["hero"]}" alt="{html.escape(n)} worship"><div class="wrap">{words}</div></div>'
    else:
        hero = f'<div class="hero plain"><div class="crossart">{CROSS.format(s=260, h=368, w=1.2)}</div><div class="wrap">{words}</div></div>'

    pcls = "portrait"
    if ph.get("pastor"):
        portrait = img(ph["pastor"], w["by"])
    elif ph.get("welcome_photo"):
        portrait = img(ph["welcome_photo"], n + " church family")
    elif ph.get("building") and not ph.get("hero"):
        portrait = img(ph["building"], n)
    else:
        pcls = "portrait wide"
        portrait = slot("A warm photo of your pastor or congregation goes here. I can take these for you.")
    note = f'<p class="note">{w["note"]}</p>' if w.get("note") else ""

    svc = "".join(f'<div><div class="day">{d}</div><div class="time">{t}</div><div class="name">{nm}</div></div>' for d, t, nm in c["services"])
    evs = "".join(f'<div class="ev"><div class="date">{a}<small>{b}</small></div><h3>{h}</h3><p>{p}</p></div>' for a, b, h, p in c["events"])

    gal = ph.get("gallery", [])
    if gal:
        big = ' class="big"'
        tiles = [f'<div{big if i == 0 else ""}>{img(f, n + " church life")}</div>' for i, f in enumerate(gal[:6])]
        if len(gal) < 3:
            tiles += [f'<div>{slot(t)}</div>' for t in ["More photos of church life", "Your congregation at worship"]]
        mosaic = "".join(tiles)
    else:
        mosaic = (f'<div class="big">{slot("Sunday worship: a wide photo of your congregation goes here. I can photograph your services.")}</div>'
                  + "".join(f'<div>{slot(t)}</div>' for t in ["Children's ministry", "Small groups", "Fellowship", "Youth"]))

    history = ""
    if ph.get("history"):
        figs = "".join(f'<figure>{img(f, cap)}<figcaption>{cap}</figcaption></figure>' for f, cap in ph["history"])
        history = f'<section class="history"><div class="wrap"><div class="eyebrow">Our story</div><h2>God has been faithful</h2><div class="row">{figs}</div></div></section>'

    mins = "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in c["ministries"])
    visit_pic = img(ph["building"], n + " building") if ph.get("building") else slot("A photo of your building and entrance helps first-time visitors find you.")
    brand = f'<a class="brand" href="#">{CROSS.format(s=22, h=31, w=2.2)}<span>{n}<small>{c["denom"]}</small></span></a>'

    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(n)}: homepage concept</title>{FONTS}<style>{css}</style></head>
<body>
<div class="concept">Concept homepage prepared for {html.escape(n)}. Not the official website. Yellow tags mark details to confirm.</div>
<div class="top">
<header><div class="wrap">{brand}
<nav><a href="#visit">Plan a visit</a><a href="#services">Services</a><a href="#events">Events</a><a href="#ministries">Ministries</a><a href="#give">Give</a></nav>
<a class="btn" href="#visit">I'm new</a></div></header>
{hero}
</div>
<div class="timesbar"><div class="wrap"><span><b>Join us:</b> {c["times_line"]}</span><span>{c["address"]}</span><a href="#visit">Get directions</a></div></div>

<section class="verse"><div class="wrap"><div class="orn">{CROSS.format(s=18, h=26, w=1.6)}</div><blockquote>&ldquo;{c["verse"][0]}&rdquo;</blockquote><cite>{c["verse"][1]}</cite></div></section>

<section class="welcome"><div class="wrap"><div class="{pcls}">{portrait}</div>
<div><div class="eyebrow">Welcome</div><h2>{w["title"]}</h2><p class="body">{w["text"]}</p><p class="sig">{w["by"]}</p>{note}</div></div></section>

<section class="services" id="services"><div class="wrap"><div class="eyebrow">Worship with us</div><h2>Service times</h2><div class="svc">{svc}</div></div></section>

<section class="events" id="events"><div class="wrap"><div class="eyebrow">Coming up</div><h2>What's happening</h2><div class="grid">{evs}</div></div></section>

<section class="gallery"><div class="wrap"><div class="eyebrow">Life at {n}</div><h2>A family that worships, serves and grows together</h2><div class="mosaic">{mosaic}</div></div></section>
{history}
<section class="mins" id="ministries"><div class="wrap"><div class="eyebrow">Find your place</div><h2>Ministries for every season of life</h2><div class="grid">{mins}</div></div></section>

<section class="visit" id="visit"><div class="wrap"><div><div class="eyebrow">Plan your visit</div><h2>We'd love to meet you</h2>
<dl><div><dt>Where</dt><dd>{c["address"]}</dd></div><div><dt>Getting here</dt><dd>{c["getting_here"]}</dd></div><div><dt>Contact</dt><dd>{c["phone"]} · {c["email"]}</dd></div></dl>
<a class="btn" href="#">Open in Google Maps</a></div><div class="pic">{visit_pic}</div></div></section>

<section class="give" id="give"><div class="wrap"><div><div class="eyebrow">Give</div><h2>Partner with us</h2><p>Give your tithes and offerings by PayNow or bank transfer. Details {TBC}</p></div><a class="btn fill" href="#">Ways to give</a></div></section>

<footer><div class="wrap"><div><b>{n}</b>{c["address"]} <br>{c["phone"]} · {c["email"]}</div><div><b>Stay connected</b>{c["socials"]}</div><div><b>Quick links</b>Sermons · Events · Contact · Data protection</div></div></footer>
</body></html>"""


if __name__ == "__main__":
    for c in CHURCHES:
        d = OUT / c["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(c))
        print("wrote", d / "index.html")
