#!/usr/bin/env python3
"""Builds the TECHSOM website as plain HTML/CSS files in ./dist.

Run:  python3 build.py
Preview: python3 -m http.server --directory dist 8000   then open http://localhost:8000
"""
import html
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "dist")

ASSETS = {
    "img/logo.png": "/home/claude/techsom/site/logo.png",
    "img/cover_bg.jpg": "/home/claude/techsom/profile/img/cover_bg.jpg",
    "img/team-maxamed-cumar.png": "/mnt/user-data/uploads/918c809b-1000180318.png",
    "img/team-maxamed-barkad.jpg": "/mnt/user-data/uploads/830ce049-image.jpg",
    "img/team-axmed-xasan.png": "/mnt/user-data/uploads/f2baf871-image.png",
    "img/team-maxamuud-cali.jpg": "/home/claude/techsom/website/team-maxamuud.jpg",
    "img/team-iid-aadan.jpg": "/home/claude/techsom/website/team-iid.jpg",
}

SERVICES = [
    dict(key="rental", icon="🏠", bg="#e4ecff", title="Haqabtire Rental House", badge=None,
         desc="Adeeggani waa mid isu keenaya kiraystaha iyo kireeyaha guryaha, si loo helo si fudud guriga kirada ah.",
         extra="App-ka ku fur, magaalada dooro, oo guri ku raadi nooca (guri, kiraal, villa ama dukaan)."),
    dict(key="studio", icon="🎬", bg="#fdeaf4", title="Somali Studio", badge=None,
         desc="Macallimiinta casharrada ayuu u duubaa, si ay u ka maarmaan kaamiro, sabuuro iyo qalin.",
         extra="Macallinku kombiyuutarka ayuu soo qaadaa, casharka ayuu duubaa, natiijadana waa sharaxaad, qoraal iyo video."),
    dict(key="lesson", icon="🤖", bg="#eee9ff", title="Macalinkaal", badge=None,
         desc="Madal casri ah oo macalimiinta ku caawiya qorsheynta casharradooda (lesson plan).",
         extra="Bot-ka Telegram-ka ku fur, dooro Create Lesson Plan, qor mawduuca, kadibna taabo GENERATE PLAN."),
    dict(key="arday", icon="📚", bg="#e6f7ef", title="Arday Caawiye", badge=None,
         desc="Adeeg Telegram bot ah oo ardayga ka caawiya inuu helo imtixaamadii hore, ka shaqeeyo, kadibna natiijadiisa si kooban loo saxo.",
         extra="Ardaydu mobilkeeda ayay ku isticmaashaa, si ay u diyaar garowdo imtixaanka."),
    dict(key="subac", icon="🎙️", bg="#fff4e0", title="Subac", badge="WALI LA DHAMMAYSTIRAYO",
         desc="Adeeg ka caawiya dadka baranaya Quraanka inay application-ka kula subciyaan. Qofku aayad ayuu akhriyaa, application-ka aayadda xigta ayuu qaadanayaa, sidaasuna qofku Quraanka oo dhan ayuu baranayaa.",
         extra=None),
    dict(key="market", icon="🛒", bg="#e0f2fe", title="Haqabtire Marketplace", badge="WALI LA DHAMMAYSTIRAYO",
         desc="Suuq ay bulshadu ku kala celin karto alaabaha cusub iyo alaabihii hore, halkaasna kuna xayeysiin karaan.",
         extra=None),
    dict(key="website", icon="🧩", bg="#e4ecff", title="Website iyo Application", badge=None,
         desc="Haddii aad dooneyso website ama application in lagu dhiso, TECHSOM waa kuu diyaar.",
         extra=None),
    dict(key="ads", icon="📢", bg="#fdeaf4", title="Xayeysiis", badge=None,
         desc="Ma doonaysaa xayeysiis TECHSOM ugu kaalay?",
         extra=None),
    dict(key="transport", icon="🚚", bg="#e0f2fe", title="Adeega Gaadiid", badge="WALI LA DHAMMAYSTIRAYO",
         desc="Waxa uu kaa caawinayaa inaad si fudud u maamulato shirkadahaaga safarka.",
         extra=None),
]

TRAINING = [
    ("💻", "#e4ecff", "Tababarka tiknoolajiyadda",
     "Isticmaalka kombiyuutarka, internet-ka, iyo app-yada casriga ah, si qof walba u fahmo tiknoolajiyadda."),
    ("💼", "#fdeaf4", "Caawinta shaqo raadinta",
     "Dadka ku caawinta inay xirfadahooda digital-ka ah u muujiyaan oo ay shaqo ka helaan suuqa."),
    ("🚀", "#eee9ff", "Shaqo-abuurka",
     "Dadka u tusaya sida ay tiknoolajiyadda ugu isticmaali karaan inay shaqo abuuraan oo dakhli helaan."),
]

FOUNDERS = [
    ("Maxamed Cumar Warsame", "GIS Specialist", "Software development and GIS (Geographical Information Systems); 1 year", "img/team-maxamed-cumar.png"),
    ("Maxamed Barkad Maxamed", "Accountant", "Accounting; 1 year", "img/team-maxamed-barkad.jpg"),
    ("Maxamuud Cali Faarax", "AI Automation Specialist", "AI automation; 1 year", "img/team-maxamuud-cali.jpg"),
    ("Iid Aadan Nuux", "Computer Science student (final year)", "Software development; 1 year", "img/team-iid-aadan.jpg"),
    ("Axmed Xasan", "University Lecturer", "Veterinary medicine (Master's degree); teaching and professional work; 2 years and a half", "img/team-axmed-xasan.png"),
]

CITIES = ["Boosaaso", "Garowe", "Hargeysa", "Muqdisho", "Jigjiga", "Dirir Dhaba"]

CSS = """
:root{--navy:#0b1f5c;--blue:#1d4ed8;--mag:#d6147a;--ink:#1f2a44;--muted:#5b6785;--line:#e3e9f6;--bg:#f6f8fd}
*{box-sizing:border-box}
body{margin:0;font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:#f1f5ff;line-height:1.6}
a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.frame{min-height:100vh}
.hdr{background:linear-gradient(rgba(228,236,255,.6),rgba(228,236,255,.6)),url(img/cover_bg.jpg) center/cover no-repeat #fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:10}
.hdr-in{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:10px 20px;flex-wrap:wrap}
.hdr img{height:50px;display:block}
.hdr a.logo{display:block}
nav{display:flex;flex-wrap:nowrap;justify-content:space-between;align-items:center;gap:10px;flex:1;min-width:0}
nav a{display:inline-block;padding:8px 16px;border-radius:999px;background:rgba(11,31,92,.08);border:none;color:var(--navy);text-decoration:none;font-weight:600;font-size:15px;transition:background .2s,color .2s}
nav a.on{background:var(--navy);color:#fff}
nav a:hover{background:var(--navy);color:#fff}
.cover{min-height:92vh;display:flex;align-items:center;justify-content:center;text-align:center;color:var(--ink);background:linear-gradient(rgba(228,236,255,.55),rgba(228,236,255,.55)),url(img/cover_bg.jpg) center/cover no-repeat #fff;padding:90px 0}
.cover .kicker{color:var(--mag)}
.chips-hero{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin:22px auto 0;max-width:820px}
.chips-hero span{padding:8px 16px;border-radius:999px;background:rgba(11,31,92,.08);color:var(--navy);font-size:15px;font-weight:600}
.kicker{font-size:13px;letter-spacing:.2em;text-transform:uppercase;font-weight:700;color:var(--navy);margin:0}
h1.hero{font-size:clamp(40px,15vw,420px);margin:14px auto 6px;width:100%;text-align:center;font-weight:800;line-height:.95;letter-spacing:0;white-space:nowrap;font-style:italic;overflow:visible}
h1.hero .c1{color:#1d4ed8}h1.hero .c2{color:#d6147a}h1.hero .c3{color:#fff;-webkit-text-stroke:.025em #0b1f5c;paint-order:stroke fill}
.tag{font-size:22px;font-weight:600;color:var(--mag);margin:0 0 26px}
.muted{color:var(--muted)}
.lead{max-width:640px;margin:0 auto 26px;font-size:18px}
.svc-list{display:block;margin-top:10px;line-height:1.9}
.svc-list strong{color:var(--navy)}
.slogan{display:block;margin-top:16px;font-size:20px;font-weight:700;color:var(--mag)}
.btns{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin-top:30px}
.btn,.btn2{display:inline-block;padding:14px 28px;border-radius:12px;font-weight:600;text-decoration:none;text-align:center;transition:transform .2s,box-shadow .25s,background .2s}
.btn{background:var(--navy);color:#fff}
.btn:hover{box-shadow:0 14px 30px rgba(29,78,216,.35);transform:translateY(-2px)}
.btn2{border:1.5px solid var(--navy);color:var(--navy);background:#fff}
.btn2:hover{background:#eef3ff;transform:translateY(-2px)}
.stamp{margin-top:30px;font-size:15px}
section.sec{padding:100px 0}
.alt{background:var(--bg)}
.sec-head{text-align:center;max-width:760px;margin:0 auto 40px}
.eyebrow{display:inline-block;background:#fdeaf4;color:var(--mag);padding:5px 14px;border-radius:999px;font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
h2{font-size:clamp(28px,4vw,38px);color:var(--navy);margin:14px 0 10px;line-height:1.2}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:24px}
.grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:28px}
.team-grid{display:flex;flex-wrap:wrap;justify-content:center;gap:24px}
.team-grid .card{flex:0 1 300px;max-width:100%}
.card{background:#fff;border:1px solid var(--line);border-radius:18px;padding:28px;box-shadow:0 10px 30px rgba(11,31,92,.07);transition:transform .25s,box-shadow .25s,border-color .25s}
.card:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(11,31,92,.14);border-color:#c7d6fb}
a.card{display:block;color:inherit;text-decoration:none}
.card.stat{text-align:center;padding:24px}
.card.stat b{display:block;font-size:40px;color:var(--mag);line-height:1.1}
.icon{width:58px;height:58px;border-radius:16px;display:flex;align-items:center;justify-content:center;font-size:26px;margin-bottom:16px}
.card h3{margin:0 0 12px;font-size:21px;color:var(--navy)}
.card p{margin:0 0 14px;color:var(--ink)}
.badge{display:inline-block;margin-bottom:12px;padding:4px 12px;border-radius:999px;background:#fff4e0;color:#b45309;font-size:12px;font-weight:700;letter-spacing:.04em}
.extra{border-top:1px solid var(--line);padding-top:14px;font-size:14px;color:var(--muted)!important}
.bullet{display:flex;gap:12px;align-items:flex-start;margin:0 0 12px}
.dot{width:10px;height:10px;border-radius:50%;background:var(--mag);margin-top:8px;flex:0 0 10px}
.chips span{display:inline-block;margin:5px;padding:8px 16px;border-radius:999px;background:#eef3ff;color:var(--navy);font-weight:600}
.photo{width:120px;height:120px;border-radius:50%;object-fit:cover;object-position:center 30%;display:block;margin:0 auto 16px;border:3px solid #fff;box-shadow:0 8px 20px rgba(11,31,92,.18)}
.initial{width:120px;height:120px;border-radius:50%;margin:0 auto 16px;background:linear-gradient(135deg,var(--navy),var(--blue));color:#fff;display:flex;align-items:center;justify-content:center;font-size:44px;font-weight:700}
.center{text-align:center}
.back{display:inline-block;margin-bottom:24px;font-weight:700;color:var(--blue);text-decoration:none}
.dark{background:var(--navy);color:#fff}
.dark h2{color:#fff}
.dark .eyebrow{background:rgba(255,255,255,.12);color:#fff}
.dark .card{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.14);box-shadow:none;color:#fff}
.dark .card p{color:#fff}
.dark .soc a{background:#fff;color:var(--navy);border-color:#fff}
footer{background:#06133b;color:#aeb9d6;padding:28px 0;text-align:center;font-size:14px}
footer a{color:#fff}
@media (max-width:900px){.grid4{grid-template-columns:repeat(2,1fr)}.grid2{grid-template-columns:1fr}}
@media (max-width:600px){
  .hdr img{height:40px}
  .hdr a.logo:last-of-type{display:none}
  nav{flex-wrap:wrap;justify-content:center}
  nav a{padding:8px 12px;font-size:14px}
  section.sec{padding:52px 0}
  .grid4{grid-template-columns:1fr 1fr}
  .btns .btn,.btns .btn2{width:100%}
  .card{padding:22px}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
"""

NAV = [
    ("index.html", "Home", "home"),
    ("services.html", "Services", "services"),
    ("training.html", "Training", "training"),
    ("customers.html", "Customers", "customers"),
    ("team.html", "Team", "team"),
    ("contact.html", "Contact", "contact"),
    ("about.html", "About", "about"),
]


def esc(text):
    return html.escape(text, quote=True)


def page(title, active, body):
    links = "".join(
        f'<a href="{href}"{" class=on" if key == active else ""}>{label}</a>'
        for href, label, key in NAV
    )
    return f"""<!DOCTYPE html>
<html lang="so">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · TECHSOM</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="frame">
<header class="hdr">
  <div class="hdr-in">
    <a class="logo" href="index.html"><img src="img/logo.png" alt="TECHSOM"></a>
    <nav>{links}</nav>
    <a class="logo" href="index.html"><img src="img/logo.png" alt="TECHSOM"></a>
  </div>
</header>
{body}
<footer><div class="wrap">TECHSOM · FIKIR, HAL-ABUUR IYO WAXSOOSAAR</div></footer>
</div>
</body>
</html>
"""


def service_card(s, link=True):
    badge = f'<div class="badge">{esc(s["badge"])}</div>' if s["badge"] else ""
    extra = f'<p class="extra">{esc(s["extra"])}</p>' if s["extra"] else ""
    inner = (f'<div class="icon" style="background:{s["bg"]}">{s["icon"]}</div>{badge}'
             f'<h3>{esc(s["title"])}</h3><p>{esc(s["desc"])}</p>{extra}')
    if link:
        return f'<a class="card" href="service-{s["key"]}.html">{inner}</a>'
    return f'<div class="card">{inner}</div>'


def index_page():
    chips = "".join(f"<span>{esc(s['title'])}</span>" for s in SERVICES)
    teasers = "".join(service_card(s) for s in SERVICES[:6])
    stats = [("100+", "macmiil"), ("9", "adeeg"), ("6", "magaalo"), ("5", "xubnood")]
    stat_html = "".join(f'<div class="card stat"><b>{n}</b><span class="muted">{t}</span></div>' for n, t in stats)
    body = f"""
<section class="cover">
  <div class="wrap">
    <p class="kicker">Website-ka Shirkadda</p>
    <h1 class="hero"><span style="color:#1d4ed8">T</span><span style="color:#1d4ed8">E</span><span style="color:#1d4ed8">C</span><span style="color:#d6147a">H</span><span style="color:#d6147a">S</span><span style="color:#ffffff;-webkit-text-stroke:.025em #0b1f5c;paint-order:stroke fill">O</span><span style="color:#ffffff;-webkit-text-stroke:.025em #0b1f5c;paint-order:stroke fill">M</span></h1>
    <p class="tag">FIKIR, HAL-ABUUR IYO WAXSOOSAAR</p>
    <p class="lead" style="margin:0 auto">TECHSOM waxay xal u keentaa dhibaatooyinka tiknoolajiyadeed ee deegaanada Soomaaliyeed.</p>
    <div class="chips-hero">{chips}</div>
    <p class="slogan" style="font-size:20px;margin:24px 0 0;font-weight:700">TECHSOM ugu kaalay hufnaan, xal iyo adeeg hufan oo tiknoolajiyadeed.</p>
    <div class="btns">
      <a class="btn" href="services.html">Adeegyadeena</a>
      <a class="btn2" href="contact.html">Nala soo xidhiidh</a>
      <a class="btn" href="https://app.somalistudio.haqabtire48.com/haqabtire.apk" target="_blank" rel="noopener">Download</a>
    </div>
    <p class="stamp">Furitaanka: <strong>Juun 2026</strong> · Jigjiga</p>
  </div>
</section>
<section style="padding:30px 0">
  <div class="wrap grid4">{stat_html}</div>
</section>
<section class="sec alt" id="adeegyada">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">Adeegyadeena</span>
      <h2>Adeegyada aan hirgelinay</h2>
      <p class="muted">Sagaal adeeg oo u dhisan inay xallinayaan dhibaatooyinka tiknoolajiyadda ee bulshada.</p>
    </div>
    <div class="grid3">{teasers}</div>
    <div class="center" style="margin-top:36px"><a class="btn" href="services.html">Eeg dhammaan adeegyada (9)</a></div>
  </div>
</section>
"""
    return page("Hordhac", "", body)


def services_page():
    cards = "".join(service_card(s) for s in SERVICES)
    body = f"""
<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">Adeegyadeena</span>
      <h2>Dhammaan adeegyada</h2>
      <p class="muted">Guji adeeg kasta si aad u aragto faahfaahinteeda.</p>
    </div>
    <div class="grid3">{cards}</div>
  </div>
</section>
"""
    return page("Adeegyada", "services", body)


SERVICE_LINKS = {
    "studio": [("Booka Somali Studio", "https://somalistudio.haqabtire48.com/")],
    "rental": [("Soo deji app-ka (APK)", "https://app.somalistudio.haqabtire48.com/haqabtire.apk")],
    "lesson": [("Furo Macalinkaal (Telegram)", "https://t.me/somalilessonplannerbot")],
    "arday": [("Furo Arday Caawiye (Telegram)", "https://t.me/somali_exam_bot?start=ref_5406189126")],
}

def service_page(s):
    badge = f'<div class="badge">{esc(s["badge"])}</div>' if s["badge"] else ""
    extra = f'<p class="muted" style="margin-top:14px;border-top:1px solid var(--line);padding-top:16px">{esc(s["extra"])}</p>' if s["extra"] else ""
    body = f"""
<section class="sec">
  <div class="wrap" style="max-width:720px">
    <a class="back" href="services.html">&larr; Dhammaan adeegyada</a>
    <div class="card">
      <div class="icon" style="background:{s['bg']}">{s['icon']}</div>
      {badge}
      <h2 style="margin-top:4px">{esc(s['title'])}</h2>
      <p style="font-size:18px">{esc(s['desc'])}</p>
      {extra}
      {''.join(f'<p style="margin-top:14px"><a class="btn" href="{u}" target="_blank" rel="noopener">{esc(t)}</a></p>' for t,u in SERVICE_LINKS.get(s['key'], []))}
    </div>
    <div class="center" style="margin-top:28px"><a class="btn" href="contact.html">Nala soo xidhiidh</a></div>
  </div>
</section>
"""
    return page(s["title"], "services", body)


def about_page():
    bullets = [
        "Renting homes easily.",
        "Cameras and lesson recording that help teachers.",
        "Technology training that opens the door to jobs and new businesses.",
        "Building websites and applications that the community can use.",
    ]
    items = "".join(f'<div class="bullet"><span class="dot"></span><p style="margin:0">{esc(b)}</p></div>' for b in bullets)
    body = f"""
<section class="sec">
  <div class="wrap" style="max-width:820px">
    <div class="sec-head" style="margin-bottom:24px">
      <span class="eyebrow">About</span>
      <h2>TECHSOM: About us and our mission</h2>
    </div>
    <p style="font-size:22px;font-weight:700;color:var(--navy);text-align:center;margin:0 0 14px">Solving technology problems for the community, and preparing people for the digital future.</p>
    <p class="muted center" style="max-width:700px;margin:0 auto 34px">Our goal is to bring simple technology services to the community, and to give training so people can use them and build their work with them.</p>
    <div class="card" style="max-width:720px;margin:0 auto 34px">{items}</div>
    <div class="card" style="max-width:720px;margin:0 auto">
      <p><strong>Telefoon / WhatsApp:</strong> +251 952 054 850</p>
      <p><strong>Email:</strong> somtechinnovative@gmail.com</p>
      <p style="margin:0"><strong>Websaydh:</strong> [Websaydhka]</p>
    </div>
  </div>
</section>
"""
    return page("About", "about", body)


def team_page():
    cards = []
    for name, role, detail, photo in FOUNDERS:
        if photo:
            head = f'<img class="photo" src="{photo}" alt="{esc(name)}">'
        else:
            initial = esc(name[0])
            head = f'<div class="initial">{initial}</div>'
        cards.append(
            f'<div class="card center">{head}<h3>{esc(name)}</h3>'
            f'<p style="font-weight:600;color:var(--mag)">{esc(role)}</p>'
            f'<p class="muted" style="font-size:15px;margin:0">{esc(detail)}</p></div>'
        )
    body = f"""
<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">Kooxda</span>
      <h2>Asaasayaasha shirkadda</h2>
      <p class="muted">Shan xubnood oo khibrad kala duwan leh, oo wada shaqeeya si ay bulshada u caawiyaan.</p>
    </div>
    <div class="team-grid">{''.join(cards)}</div>
  </div>
</section>
"""
    return page("Kooxda", "team", body)


def customers_page():
    chips = "".join(f"<span>{esc(c)}</span>" for c in CITIES)
    body = f"""
<section class="sec">
  <div class="wrap" style="max-width:820px">
    <div class="sec-head">
      <span class="eyebrow">Macaamiisha</span>
      <h2>Ilaa 100 macmiil oo adeegyadeena isticmaala</h2>
      <p class="muted">Macaamiisha ugu muhiimsan waa macallimiinta, oo ka caawinaya inay casharradooda diyaariyaan oo duubaan.</p>
    </div>
    <div class="card" style="padding:36px">
      <p style="margin:0 0 16px;font-weight:700;color:var(--navy);font-size:18px">📍 Meelaha aan ka shaqeyno</p>
      <div class="chips">{chips}</div>
    </div>
  </div>
</section>
"""
    return page("Macaamiisha", "customers", body)


def training_page():
    cards = "".join(
        f'<div class="card"><div class="icon" style="background:{bg}">{icon}</div>'
        f'<h3>{esc(title)}</h3><p class="muted" style="font-size:15px">{esc(text)}</p>'
        f'<p class="extra">[Muddada iyo goobta ayaa la dhigi doonaa]</p></div>'
        for icon, bg, title, text in TRAINING
    )
    body = f"""
<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">Tababarka bulshada</span>
      <h2>Tababaro tiknoolajiyadeed oo bulshada waxtar u leh</h2>
      <p class="muted">Tababaradan waxaa loogu talagalay in bulshadu xirfado casri ah baratao, shaqo raadsato, iyo shaqo-abuur sameysato.</p>
    </div>
    <div class="grid3">{cards}</div>
  </div>
</section>
"""
    return page("Tababarka", "training", body)


def contact_page():
    social = "".join(
        f'<a class="btn2" href="#" data-social-link="pending">{name}</a>'
        for name in ["TikTok", "Facebook", "Telegram"]
    ) + '<a class="btn2" href="https://wa.me/251952054850" target="_blank" rel="noopener">WhatsApp</a>'
    body = f"""
<section class="sec dark">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">Xiriir</span>
      <h2>Nagala soo xidhiidh</h2>
      <p>Waxaad nala soo xiriiri kartaa telefoon, email, ama social media-ka.</p>
    </div>
    <div class="grid2">
      <div class="card" style="padding:36px">
        <p><strong>Telefoon / WhatsApp:</strong> +251 952 054 850</p>
        <p><strong>Email:</strong> <a href="mailto:somtechinnovative@gmail.com">somtechinnovative@gmail.com</a></p>
        <p><strong>Websaydh:</strong> [Websaydhka]</p>
        <p style="margin:0"><strong>Goobaha:</strong> {esc(', '.join(CITIES))}</p>
      </div>
      <div class="card" style="padding:36px">
        <p style="font-weight:700;font-size:18px">Social media</p>
        <div class="soc" style="display:flex;flex-wrap:wrap;gap:12px">{social}</div>
      </div>
    </div>
  </div>
</section>
"""
    return page("Xiriir", "contact", body)


def write(name, content):
    with open(os.path.join(DIST, name), "w", encoding="utf-8") as f:
        f.write(content)


def main():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(os.path.join(DIST, "img"))
    for rel, src in ASSETS.items():
        shutil.copyfile(src, os.path.join(DIST, rel))
    write(".nojekyll", "")
    write("style.css", CSS.strip() + "\n")
    write("index.html", index_page())
    write("services.html", services_page())
    for s in SERVICES:
        write(f"service-{s['key']}.html", service_page(s))
    write("about.html", about_page())
    write("team.html", team_page())
    write("customers.html", customers_page())
    write("training.html", training_page())
    write("contact.html", contact_page())
    print("built", len(SERVICES) + 8, "pages in", DIST)


if __name__ == "__main__":
    main()
