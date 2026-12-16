#!/usr/bin/env python3
"""Generates index.html and the service pages. Run: python3 build.py"""
import json, pathlib
ROOT = pathlib.Path(__file__).parent

NAME = "Metro Brake & Tire"
PHONE = "734-999-5595"
TEL = "+17349995595"
ADDR1 = "35235 Warren Rd"
ADDR2 = "Westland, MI 48185"
BASE = "https://bilalnaveed20023.github.io/metro-brake-tire/"

PH = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>'
MARK = '''<svg class="brand__mark" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="17" fill="none" stroke="currentColor" stroke-width="2.4"/><circle cx="20" cy="20" r="5" fill="currentColor"/><g fill="currentColor"><circle cx="20" cy="9.5" r="1.9"/><circle cx="29.1" cy="14.75" r="1.9"/><circle cx="29.1" cy="25.25" r="1.9"/><circle cx="20" cy="30.5" r="1.9"/><circle cx="10.9" cy="25.25" r="1.9"/><circle cx="10.9" cy="14.75" r="1.9"/></g></svg>'''
BRAND = f'<a class="brand" href="index.html" aria-label="{NAME} home"><img src="assets/logo.jpg" alt="{NAME}" width="150" height="150"></a>'

SERVICES = [
 dict(slug="brake-service", img="brake-service", q="brakes", name="Brake Service", title="Brake Repair in Westland, MI",
  desc="Brake inspections, pads, rotors and brake repair in Westland, MI. Walk-ins welcome at Metro Brake & Tire on Warren Rd.",
  h1="Brakes you can trust.", intro="Squealing, grinding or a soft pedal? Come in, and we will check your brakes and tell you what they need.",
  card="Pads, rotors and full brake inspections. Walk in, get an honest answer, and get back on the road safely.",
  body=["Your brakes are the one system you cannot afford to guess about. We inspect them, show you what we find, and explain what needs attention now and what can wait.",
        "Walk-ins are welcome, and you get the estimate before any work begins."],
  handle=["Brake inspections","Brake pad replacement","Rotor service and replacement","Noise, vibration and soft-pedal diagnosis"],
  faqs=[("How do I know my brakes need work?","Squealing, grinding, vibration when stopping or a soft pedal are common warning signs. Bring it in and we will inspect it."),
        ("Do I need an appointment?","No, walk-ins are welcome. Calling ahead helps us plan your time."),
        ("Will I get a price first?","Yes. You get the estimate before we start any work.")],
  related=["tires","suspension"]),
 dict(slug="tires", img="tires", q="tires", name="Tires", title="Tire Shop in Westland, MI",
  desc="New tires, installation and tire service in Westland, MI. Walk-ins welcome at Metro Brake & Tire on Warren Rd.",
  h1="The right tires, fitted right.", intro="Flat, worn or just due for a set? We will help you find the right tire and get it on properly.",
  card="Tire sales and service. Tell us what you drive and how you drive, and we will fit you with the right set.",
  body=["Good tires change how a car stops, handles and wears. We help you choose a set that suits your vehicle and your budget, and we install them properly.",
        "Stop by or call, and bring the vehicle in if you are not sure what you need."],
  handle=["Tire sales and installation","Flat and puncture checks","Tire inspections","Help choosing the right tire for your vehicle"],
  faqs=[("Can I just walk in for tires?","Yes, walk-ins are welcome."),
        ("How do I know if I need new tires?","Low tread, cracks, bulges, uneven wear or repeated flats are signs. We can look at them with you."),
        ("Do you work on brakes at the same visit?","Yes. We do brakes, tires and suspension under one roof, so one visit can cover them all.")],
  related=["brake-service","suspension"]),
 dict(slug="oil-change", img="oil-change", q="oil", name="Oil Change", title="Oil Change in Westland, MI",
  desc="Quick, honest oil changes in Westland, MI. Walk-ins welcome at Metro Brake & Tire on Warren Rd.",
  h1="Oil changes, no runaround.", intro="The simplest way to protect your engine. Stop in, and we will take care of it.",
  card="Routine oil changes and maintenance, done properly, with a quick look-over so small issues stay small.",
  body=["Regular oil changes are the cheapest way to keep an engine healthy. We handle them quickly, and let you know if we spot anything that needs attention.",
        "Early drop-off and a comfortable waiting area make it easy to fit into your day."],
  handle=["Oil and filter changes","Routine maintenance","Fluid level checks","Look-over for developing issues"],
  faqs=[("Do I need an appointment?","No, walk-ins are welcome."),
        ("Can I wait while it is done?","Yes, we have a climate-controlled waiting area with Wi-Fi."),
        ("Can I drop the car off early?","Yes, we offer early-bird drop-off. Call to arrange it.")],
  related=["diagnostics","brake-service"]),
 dict(slug="diagnostics", img="diagnostics", q="diagnostics", name="Diagnostics", title="Auto Diagnostics in Westland, MI",
  desc="Car diagnostics in Westland, MI: no-start, battery, noise and vibration problems. Metro Brake & Tire on Warren Rd.",
  h1="Find the problem. Fix the right thing.", intro="A noise you cannot place, a car that will not start, a vibration that is new. We track down the cause.",
  card="No-start, noise, vibration and battery problems. We find the actual cause before you spend a dollar.",
  body=["Guessing at repairs gets expensive. We diagnose first, so you only pay to fix what is actually wrong.",
        "Describe what is happening and when, and we will take it from there."],
  handle=["No-start diagnosis","Battery and charging checks","Noise diagnosis","Vibration diagnosis"],
  faqs=[("What can you diagnose?","No-start problems, battery issues, unusual noises and vibrations, among others. Call and describe the symptoms."),
        ("Will you tell me the cost before fixing it?","Yes. You will know the cost before we do the repair."),
        ("Can I drop it off and have it looked at later?","Yes. We offer early drop-off and vehicle pick-up and drop-off. Call to arrange it.")],
  related=["battery-lights","suspension"]),
 dict(slug="suspension", img="suspension", q="suspension", name="Suspension", title="Suspension Repair in Westland, MI",
  desc="Suspension inspection and repair in Westland, MI. Walk-ins welcome at Metro Brake & Tire on Warren Rd.",
  h1="A smoother, safer ride.", intro="Clunks, bounce, pulling or uneven tire wear can all point to suspension. We will take a look.",
  card="Clunks, bounce and uneven tire wear. We inspect your suspension and fix what is worn out.",
  body=["Worn suspension affects handling, braking and tire life. We inspect it, explain what we find, and repair what needs it.",
        "It pairs naturally with brake and tire work, so we can look at everything in one visit."],
  handle=["Suspension inspection","Suspension repair","Ride and handling problems","Uneven tire wear diagnosis"],
  faqs=[("How do I know my suspension is worn?","A bouncy ride, clunking over bumps, pulling to one side or uneven tire wear are common signs."),
        ("Can you check it with a brake or tire job?","Yes, we can look at brakes, tires and suspension together."),
        ("Do I need an appointment?","Walk-ins are welcome.")],
  related=["tires","brake-service"]),
 dict(slug="battery-lights", img="battery-lights", q="battery", name="Battery & Lights", title="Car Battery & Lights in Westland, MI",
  desc="Battery testing and replacement and headlight and light repair in Westland, MI. Metro Brake & Tire on Warren Rd.",
  h1="Start every time. See every road.", intro="A slow start, a dead battery or a light that is out. We will get it sorted.",
  card="Battery testing and replacement, plus lights. Stop in when your car is slow to start or a bulb is out.",
  body=["A weak battery usually shows up at the worst moment. We test it, replace it if it needs replacing, and check that your lights are all working.",
        "Working lights are a safety issue and a ticket waiting to happen, so we take care of those too."],
  handle=["Battery testing","Battery replacement","Headlights and other lights","No-start diagnosis"],
  faqs=[("How do I know if my battery is failing?","Slow starts, dim lights or a battery that is several years old are common signs. We can test it."),
        ("Can you check my lights?","Yes, we can check and fix headlights and other lights."),
        ("Can I walk in?","Yes, walk-ins are welcome.")],
  related=["diagnostics","oil-change"]),
]
BY = {s["slug"]: s for s in SERVICES}

OG = '''<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="canonical" href="{base}{page}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Metro Brake &amp; Tire">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{base}{page}">
<meta property="og:image" content="{base}assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{base}assets/og.jpg">'''

def esc(s): return s.replace("&", "&amp;").replace('"', "&quot;")

def head(title, desc, page, extra="", intro=False):
    full = f"{title} | {NAME}"
    og = OG.format(base=BASE, page=page, title=esc(full), desc=esc(desc))
    intro_js = '''<script>
try{var q=location.search.indexOf('intro')>-1;if((q||!sessionStorage.getItem('mbtIntro'))&&!matchMedia('(prefers-reduced-motion: reduce)').matches){document.documentElement.classList.add('has-intro');sessionStorage.setItem('mbtIntro','1')}}catch(e){}
</script>''' if intro else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#0b0b0c">
<link rel="icon" href="assets/favicon.png" type="image/png">
{og}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700;800&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
{intro_js}
<link rel="stylesheet" href="styles.css">
{extra}
</head>
'''

def nav(sub):
    p = "index.html" if sub else ""
    cls = "nav is-solid" if sub else "nav"
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="{cls}" id="nav">
  <div class="wrap nav__in">
    {BRAND}
    <nav class="nav__links" aria-label="Primary">
      <a href="{p}#services">Services</a>
      <a href="{p}#dropoff">Drop-off</a>
      <a href="tires.html">Tires</a>
      <a href="{p}#why">Why Us</a>
      <a href="{p}#faq">FAQ</a>
      <a href="{p}#visit">Visit</a>
    </nav>
    <a class="btn btn--sm btn--solid nav__cta" href="tel:{TEL}">{PH} {PHONE}</a>
  </div>
</header>
<main id="main">
'''

def foot(extra_js=""):
    return f'''</main>
<footer class="foot">
  <div class="wrap foot__in">
    <div>{BRAND}<p>Brakes, tires and honest service in Westland.</p></div>
    <div><p>{ADDR1}<br>{ADDR2}</p><p><a href="tel:{TEL}">{PHONE}</a></p></div>
    <p class="foot__copy">&copy; <span id="yr">2026</span> {NAME}</p>
  </div>
  <p class="wrap foot__demo">Design preview prepared for {NAME}. Not the official website.</p>
</footer>
<a class="callbar" href="tel:{TEL}" aria-label="Call {NAME}">{PH} Call now &middot; {PHONE}</a>
<script src="config.js"></script>
<script src="script.js"></script>
{extra_js}
</body>
</html>
'''

def cta(slug=None):
    q = f"?service={slug}" if slug else ""
    return f'''<section class="cta reveal">
  <div class="wrap cta__in">
    <h2>Walk-ins welcome.</h2>
    <p>Stop by, call, or send us the details and we will get back to you.</p>
    <div class="hero__actions">
      <a class="btn btn--solid" href="tel:{TEL}">{PH} Call {PHONE}</a>
      <a class="btn btn--ghost" href="index.html{q}#quote">Request a quote</a>
    </div>
  </div>
</section>
'''


def opts(vals, ph):
    return f'<option value="">{ph}</option>' + "".join(f'<option>{v}</option>' for v in vals)

FINDER = f'''<div class="finder" data-finder>
  <div class="finder__tabs" role="tablist">
    <button type="button" class="is-on" data-tab="size" role="tab">Shop by size</button>
    <button type="button" data-tab="vehicle" role="tab">Shop by vehicle</button>
  </div>
  <form class="finder__form" data-pane="size">
    <label>Width<select name="w" required>{opts([155,165,175,185,195,205,215,225,235,245,255,265,275,285,295,305,315,325,335],"Width")}</select></label>
    <label>Ratio<select name="r" required>{opts([25,30,35,40,45,50,55,60,65,70,75,80,85],"Ratio")}</select></label>
    <label>Rim<select name="d" required>{opts(range(13,25),"Rim")}</select></label>
    <button class="btn btn--solid" type="submit">Find tires</button>
  </form>
  <form class="finder__form finder__form--v" data-pane="vehicle" hidden>
    <label>Vehicle type<select name="vt" required><option value="">Choose one</option><option value="car">Car or sedan</option><option value="suv">Crossover or SUV</option><option value="truck">Pickup truck</option></select></label>
    <label>Year<input name="y" placeholder="2019" inputmode="numeric" maxlength="4"></label>
    <label>Make<input name="m" placeholder="Ford"></label>
    <label>Model<input name="mo" placeholder="F-150"></label>
    <button class="btn btn--solid" type="submit">Find tires</button>
  </form>
  <p class="finder__hint">Size is printed on your tire sidewall, like <b>225/65R17</b>. We always confirm fit and price before ordering.</p>
</div>'''

def faq_html(faqs):
    return "\n".join(f"<details{' open' if i == 0 else ''}><summary>{q}</summary><p>{a}</p></details>" for i, (q, a) in enumerate(faqs))

def service_page(s):
    ld = json.dumps({"@context": "https://schema.org", "@type": "Service", "name": s["name"],
        "provider": {"@type": "AutoRepair", "name": NAME, "telephone": "+1-734-999-5595",
        "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Westland", "addressRegion": "MI", "postalCode": "48185"}},
        "areaServed": "Westland, MI"})
    fq = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faqs"]]})
    extra = f'<script type="application/ld+json">{ld}</script>\n<script type="application/ld+json">{fq}</script>'
    handle = "\n".join(f"<li>{x}</li>" for x in s["handle"])
    body = "\n".join(f"<p>{p}</p>" for p in s["body"])
    related = "\n".join(f'<a class="rel" href="{r}.html"><span>{BY[r]["name"]}</span><i>&rarr;</i></a>' for r in s["related"])
    page = head(s["title"], s["desc"], s["slug"] + ".html", extra) + '<body class="sub">\n' + nav(True) + f'''
<section class="phero">
  <div class="phero__bg" aria-hidden="true"><div class="hero__grid"></div></div>
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / <a href="index.html#services">Services</a> / {s["name"]}</p>
    <p class="kicker">Westland, MI</p>
    <h1>{s["h1"]}</h1>
    <p class="lede">{s["intro"]}</p>
    <div class="hero__actions">
      <a class="btn btn--solid" href="tel:{TEL}">{PH} Call {PHONE}</a>
      <a class="btn btn--ghost" href="index.html?service={s["q"]}#quote">Get a free quote</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap pgrid">
    <div class="prose reveal">
      <h2>{s["name"]} at {NAME}</h2>
      {body}
      <h3>What we handle</h3>
      <ul class="ticks">{handle}</ul>
    </div>
    <aside class="side reveal">
      <h3>Good to know</h3>
      <ul class="side__list">
        <li><strong>Walk-ins welcome</strong></li>
        <li><strong>Early-bird drop-off</strong> available</li>
        <li><strong>Waiting area</strong> with Wi-Fi</li>
        <li><strong>Open Mon to Sat</strong></li>
      </ul>
      <a class="btn btn--solid" href="tel:{TEL}">{PH} {PHONE}</a>
    </aside>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap faq">
    <div class="reveal"><p class="kicker">Questions</p><h2>{s["name"]}: common questions.</h2></div>
    <div class="faq__list reveal">{faq_html(s["faqs"])}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <p class="kicker reveal">Related services</p>
    <div class="rels reveal">{related}<a class="rel" href="index.html#visit"><span>Visit the shop</span><i>&rarr;</i></a></div>
  </div>
</section>
''' + cta(s["q"]) + foot()
    (ROOT / f'{s["slug"]}.html').write_text(page)

def index_page():
    desc = "Brake, tire, oil change, diagnostic and suspension service in Westland, MI. Walk-ins welcome. Call Metro Brake & Tire at 734-999-5595."
    ld = json.dumps({"@context": "https://schema.org", "@type": "AutoRepair", "name": NAME, "telephone": "+1-734-999-5595",
        "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Westland", "addressRegion": "MI", "postalCode": "48185", "addressCountry": "US"},
        "areaServed": "Westland, MI"})
    cards = "\n".join(
        f'''<a class="card reveal" href="{s["slug"]}.html"><div class="card__media"><img src="assets/photos/services/{s["img"]}.jpg" alt="" width="800" height="520" loading="lazy"><span class="card__no">0{i}</span></div><div class="card__body"><h3>{s["name"]}</h3><p>{s["card"]}</p><span class="card__more">Learn more &rarr;</span></div></a>'''
        for i, s in enumerate(SERVICES, 1))
    faqs = [("Do I need an appointment?", "No, walk-ins are welcome. For a bigger job, call ahead so we can set aside the time."),
            ("Do you offer pick-up and drop-off?", "Yes, we offer vehicle pick-up and drop-off, and early-bird drop-off. Call to arrange it."),
            ("Can I wait while you work?", "Yes, we have a climate-controlled waiting area with Wi-Fi."),
            ("What do you work on?", "Brakes, tires, oil changes, diagnostics, suspension, batteries and lights, and more. Call if you do not see what you need."),
            ("Will I get a price first?", "Yes. You get the estimate before any work begins.")]
    page = head("Brakes, Tires & Auto Repair in Westland, MI", desc, "", f'<script type="application/ld+json">{ld}</script>', intro=True) + '<body>\n' + f'''
<div class="intro" aria-hidden="true"><div class="intro__in"><div class="intro__logo brand"><img src="assets/logo.jpg" alt="" width="150" height="150"></div><span class="intro__line"></span></div></div>
''' + nav(False) + f'''
<section class="hero" id="top">
  <div class="hero__bg" aria-hidden="true">
    <div class="hero__photo" data-photo="hero.jpg"></div>
    <div class="hero__grid"></div>
    <svg class="hero__ring" viewBox="0 0 600 600"><circle cx="300" cy="300" r="290" fill="none" stroke="currentColor"/><circle cx="300" cy="300" r="230" fill="none" stroke="currentColor" stroke-dasharray="2 10"/><circle cx="300" cy="300" r="170" fill="none" stroke="currentColor"/></svg>
  </div>
  <div class="wrap hero__in">
    <p class="eyebrow reveal"><span class="dot"></span> <span id="openNow">Westland, Michigan</span></p>
    <h1 class="reveal">Brakes. Tires.<br>Done <em>right.</em></h1>
    <p class="lede reveal">Walk-ins welcome. Honest brake, tire and suspension service in Westland, with early drop-off and a comfortable place to wait.</p>
    <div class="hero__actions reveal">
      <a class="btn btn--solid" href="tel:{TEL}">{PH} Call {PHONE}</a>
      <a class="btn btn--ghost" href="#quote">Get a free quote</a>
    </div>
  </div>
  <div class="wrap">
    <ul class="trust reveal">
      <li><strong>Walk-ins</strong><span>Always welcome</span></li>
      <li><strong>6 days</strong><span>Open Monday to Saturday</span></li>
      <li><strong>Early</strong><span>Drop-off available</span></li>
      <li><strong>Wi-Fi</strong><span>Climate-controlled waiting area</span></li>
    </ul>
  </div>
</section>

<section class="section" id="services">
  <div class="wrap">
    <header class="sec-head reveal">
      <p class="kicker">01 / Services</p>
      <h2>Stop, steer and start. Covered.</h2>
      <p>The systems that keep you safe and moving, handled under one roof. Tell us what is wrong and we will give you a straight answer.</p>
    </header>
    <div class="cards">
{cards}
    </div>
  </div>
</section>

<section class="section section--alt" id="dropoff">
  <div class="wrap split">
    <div class="split__text reveal">
      <p class="kicker">02 / Your time</p>
      <h2>Repairs that fit your day.</h2>
      <p>Nobody wants to lose a whole day to a car repair. We make it easy: drop it off early, wait in comfort, or let us handle the pick-up and drop-off.</p>
      <ul class="ticks">
        <li>Walk-ins welcome, no appointment needed</li>
        <li>Early-bird drop-off before work</li>
        <li>Vehicle pick-up and drop-off, call to arrange</li>
        <li>Climate-controlled waiting area with Wi-Fi</li>
      </ul>
      <a class="btn btn--solid" href="tel:{TEL}">Call to arrange</a>
    </div>
    <div class="shot reveal"><div class="shot__img" data-photo="shop-counter.jpg"></div></div>
  </div>
</section>

<section class="section tband" id="tires">
  <div class="wrap tband__in">
    <div class="reveal">
      <p class="kicker">Tire shop</p>
      <h2>Need new tires? Start here.</h2>
      <p>Pick your size or your vehicle. We confirm fit and price, then install them the same day when we can.</p>
      <a class="card__more tband__more" href="tires.html">See all tires &rarr;</a>
    </div>
    <div class="reveal">{FINDER}</div>
  </div>
</section>

<section class="section section--alt" id="inside">
  <div class="wrap inside">
    <div class="inside__text reveal">
      <p class="kicker">Inside the shop</p>
      <h2>Garage walls, real character.</h2>
      <p>Step inside and you will notice the signs. Vintage oil cans, racing cars and enamel badges cover the walls, because this is a shop run by people who love cars.</p>
      <div class="signs" aria-hidden="true">
        <div class="sign sign--round"><span>Metro</span><b>Brake &amp; Tire</b><i>Westland, MI</i></div>
        <div class="sign sign--tin"><span>Walk-ins</span><b>Welcome</b></div>
        <div class="sign sign--shield"><span>Honest</span><b>Estimates</b></div>
        <div class="sign sign--round sign--alt"><span>Brakes</span><b>&amp; Tires</b><i>Done right</i></div>
        <div class="sign sign--tin sign--y"><span>Early</span><b>Drop-off</b></div>
      </div>
    </div>
    <figure class="inside__photo reveal"><div class="shot__img" data-photo="shop-wall.jpg"></div></figure>
  </div>
</section>

<section class="section" id="process">
  <div class="wrap">
    <header class="sec-head reveal"><p class="kicker">03 / How it works</p><h2>Simple from the first call.</h2></header>
    <ol class="steps">
      <li class="reveal"><span>1</span><h3>Walk in or call</h3><p>Tell us what the car is doing. No appointment needed for most jobs.</p></li>
      <li class="reveal"><span>2</span><h3>Inspect and estimate</h3><p>We find the cause and give you the price before any work starts.</p></li>
      <li class="reveal"><span>3</span><h3>Fixed properly</h3><p>The work gets done right, and you drive away with confidence.</p></li>
    </ol>
  </div>
</section>

<section class="section section--alt" id="why">
  <div class="wrap">
    <header class="sec-head reveal"><p class="kicker">04 / Why Metro</p><h2>A neighborhood shop that respects your time.</h2></header>
    <div class="why">
      <div class="why__item reveal"><h3>Walk-in friendly</h3><p>No appointment needed. Pull in, and we will take a look.</p></div>
      <div class="why__item reveal"><h3>Honest estimates</h3><p>You hear what the car needs and what it costs before we start.</p></div>
      <div class="why__item reveal"><h3>Brakes and tires, together</h3><p>The systems that matter most for safety, handled in one visit.</p></div>
      <div class="why__item reveal"><h3>Local, in Westland</h3><p>On Warren Rd, close to home. Easy to get to and easy to deal with.</p></div>
    </div>
    <div class="rating reveal">
      <p>See what Westland drivers say about us on Google and Yelp, then come see for yourself.</p>
      <a class="btn btn--ghost" target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&query=Metro+Brake+%26+Tire+35235+Warren+Rd+Westland+MI">Read our reviews</a>
    </div>
  </div>
</section>

<section class="section" id="faq-wrap">
  <div class="wrap faq" id="faq">
    <div class="reveal"><p class="kicker">05 / Questions</p><h2>Good to know before you come in.</h2>
      <div class="area"><h3>Serving</h3><p>Westland, Garden City, Wayne, Livonia, Inkster, Canton and nearby.</p></div></div>
    <div class="faq__list reveal">{faq_html(faqs)}</div>
  </div>
</section>

<section class="section section--alt" id="visit">
  <div class="wrap">
    <header class="sec-head reveal"><p class="kicker">06 / Visit</p><h2>Tell us what your car needs.</h2><p>Call or send a message and we will get back to you.</p></header>
    <div class="visit">
      <div class="visit__info reveal">
        <dl>
          <div><dt>Phone</dt><dd><a href="tel:{TEL}">{PHONE}</a></dd></div>
          <div><dt>Address</dt><dd>{ADDR1}<br>{ADDR2}</dd></div>
          <div><dt>Hours</dt><dd>Mon to Fri 8am to 6pm<br>Sat 8am to 3pm<br>Sun closed</dd></div>
        </dl>
        <a class="btn btn--solid" target="_blank" rel="noopener" href="https://www.google.com/maps/dir/?api=1&destination=35235+Warren+Rd+Westland+MI+48185">Get directions</a>
      </div>
      <form class="form reveal" id="quote" novalidate>
        <div class="form__ok" id="formOk" hidden tabindex="-1"><h3>Request received.</h3><p>Thanks, we have your details and will get back to you shortly. Need an answer right now? Call us.</p><a class="btn btn--solid" href="tel:{TEL}">Call {PHONE}</a></div>
        <div class="form__fields" id="formFields">
        <input type="text" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="row"><label>Name<input name="name" autocomplete="name" required></label><label>Phone<input name="phone" type="tel" autocomplete="tel" required></label></div>
        <div class="row"><label>Email <small>(optional)</small><input name="email" type="email" autocomplete="email"></label>
          <label>Best way to reach you<select name="contact"><option>Call me</option><option>Text me</option><option>Email me</option></select></label></div>
        <label>Vehicle <small>(year, make, model)</small><input name="vehicle" placeholder="e.g. 2016 Ford Escape"></label>
        <label>What do you need?
          <select name="service" id="svc">
            <option value="brakes">Brake service</option><option value="tires">Tires</option><option value="oil">Oil change</option>
            <option value="diagnostics">Diagnostics</option><option value="suspension">Suspension</option><option value="battery">Battery or lights</option><option value="other">Something else</option>
          </select></label>
        <label>Details<textarea name="message" rows="4" placeholder="Tell us what is going on"></textarea></label>
        <div class="upload"><label class="upload__btn" for="photos">Add photos <small>(optional, up to 3)</small></label><input id="photos" name="photos" type="file" accept="image/*" multiple><ul class="upload__list" id="photoList"></ul></div>
        <button class="btn btn--solid" type="submit" id="formBtn">Send request</button>
        <p class="form__note" id="formNote" role="status">By sending this you agree we may call, text or email you about your request. For the fastest reply, call us.</p>
        </div>
      </form>
    </div>
    <div class="map reveal"><iframe title="Map to {NAME}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=35235+Warren+Rd,+Westland,+MI+48185&amp;z=15&amp;output=embed"></iframe></div>
  </div>
</section>
''' + foot('<script src="form.js"></script>')
    (ROOT / "index.html").write_text(page)



PRODUCTS = [
 # brand, line, tag, cats, blurb
 ("Goodyear","Assurance WeatherReady 2","All-season","all-season car",  "Built to adapt as the weather changes, with all-season traction for wet, dry and wintry roads."),
 ("Goodyear","Assurance ComfortDrive","All-season","all-season car",    "A smooth, quiet, comfortable ride with all-season traction in dry, wet and snowy conditions."),
 ("Goodyear","Assurance All-Season","All-season","all-season car",       "A trusted everyday classic with dependable all-season traction."),
 ("Goodyear","Eagle F1 Asymmetric 6","Performance","performance all-season","Ultra-high-performance grip and confident handling for drivers who want more from the road."),
 ("Goodyear","Eagle Sport All-Season","Performance","performance all-season","Responsive handling and strong grip in wet and dry conditions, in an all-season tire."),
 ("Goodyear","Eagle F1 SuperCar 3","Performance","performance",           "Made for performance enthusiasts who want the best in dry handling."),
 ("Goodyear","Wrangler Steadfast HT","Highway","truck all-season",       "Comfortable highway tire for trucks and SUVs, with deeper, wider grooves for grip."),
 ("Goodyear","Wrangler DuraTrac RT","All-terrain","truck all-terrain",   "Weather-tested, terrain-ready tread for pavement, gravel, mud and snow."),
 ("Goodyear","Wrangler All-Terrain Adventure with Kevlar","All-terrain","truck all-terrain","Kevlar-reinforced construction for tougher sidewalls on all-terrain adventures."),
 ("Goodyear","Ultra Grip Performance+","Winter","winter car",            "Winter handling and stopping on snow and ice for cars and crossovers."),
 ("Goodyear","Ultra Grip Performance+ SUV","Winter","winter truck",      "Winter traction and control for SUVs and crossovers."),
 ("Goodyear","WinterCommand","Winter","winter car truck",                "Stronger grip and enhanced snow braking when the roads turn bad."),
 ("Goodyear","Endurance Trailer","Trailer","trailer",                    "Reliable, heavy-duty tires for trailers and big hauling jobs."),
 ("Cooper","Discoverer Stronghold AT","All-terrain","truck all-terrain", "Tough all-terrain tire for trucks and SUVs that work hard."),
 ("Cooper","Discoverer Rugged Trek","All-terrain","truck all-terrain",   "Rugged all-terrain tread for trucks and SUVs on and off the road."),
 ("Cooper","Discoverer HT3","Highway","truck all-season",                "Highway-terrain tire for trucks and SUVs focused on everyday comfort and mileage."),
 ("Cooper","Discoverer Snow Claw","Winter","winter truck",               "Winter tire for trucks and SUVs that need grip in snow."),
 ("Cooper","Cobra Radial G/T","Performance","performance",              "Classic raised-white-letter muscle-car tire."),
 ("Kelly","Safari AT","All-terrain","truck all-terrain",                 "Value-minded all-terrain tire for pickups and SUVs."),
]
CHIPS = [("all","All tires"),("all-season","All-season"),("winter","Winter"),("performance","Performance"),("truck","Truck and SUV"),("all-terrain","All-terrain"),("trailer","Trailer")]

TYPES = [('All-season', 'Year-round grip for daily commuting, with a smooth, quiet ride.', 'Most cars, crossovers and minivans'), ('Winter and snow', 'Soft rubber and deep sipes for ice, slush and Michigan cold.', 'Anyone who drives through winter'), ('Performance', 'Sharper steering and stronger cornering for spirited driving.', 'Sedans, coupes and sports cars'), ('Truck and SUV', 'Load-rated tires built for towing, hauling and daily driving.', 'Pickups, SUVs and vans'), ('All-terrain', 'Tough sidewalls and aggressive tread for gravel, dirt and mud.', 'Off-road and work trucks'), ('Trailer and light truck', 'Tires for trailers, work vans and heavier loads.', 'Contractors and fleet vehicles')]
SIZE_PARTS = [("225","Width in millimeters"),("65","Sidewall height as a percent of width"),("R17","Radial build, fits a 17-inch wheel")]
TIRE_SERVICES = ["Mounting and balancing","Tire installation, new set or single","Tire rotation","Flat repair and patching","Tire pressure monitor (TPMS) service","Wheel alignment","Seasonal tire swap","Tire pressure and tread check"]
TIRE_FAQS = [("Do I have to buy tires from you to get them installed?","Call and ask. We will tell you what we can do for tires you bring in."),
("How do I find my tire size?","Look at the sidewall of your current tire. You will see a code like 225/65R17. The door jamb sticker on the driver side also lists it."),
("Do you do flat repairs?","Yes. Pull in and we will check whether the tire can be safely patched."),
("How long does a tire install take?","Often within the hour for a full set when we have them. Call ahead for the exact wait."),
("Should I replace all four tires?","Not always, but tread depth should match closely, especially on all-wheel-drive. We will tell you honestly what your car needs.")]

def tires_page():
    desc = "Tires in Westland, MI: all-season, winter, performance, truck and SUV. Find your size, then call Metro Brake & Tire at 734-999-5595."
    fq = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in TIRE_FAQS]})
    chips = "".join(f'<button type="button" class="chip{" is-on" if k=="all" else ""}" data-f="{k}">{l}</button>' for k,l in CHIPS)
    import re as _re
    def slug(n): return _re.sub(r"[^a-z0-9]+", "-", n.lower().replace("+", " plus ").replace("with kevlar", "").replace("g/t", "gt")).strip("-")
    def classify(n):
        l = " " + n.lower() + " "
        if "trailer" in l: return "Trailer", "trailer"
        if any(k in l for k in ["alpin","x-ice","arctic","iceguard","viking","winter"]):
            return "Winter", "winter" + (" truck" if any(k in l for k in ["suv","grabber"," lt"]) else " car")
        if any(k in l for k in ["t/a ko","mud-terrain","trail-terrain","hd-terrain"," a/t2"," a/t4"," a/t "," a/tx"," a/tsport","grabber apt","grabber x3","x-at","x-mt"," m/t","terraincontact a/t"," a/t g"]): return "All-terrain", "truck all-terrain"
        if any(k in l for k in ["ltx","latitude tour","advantage control ht","h/t","grabber hts","grabber hd","geolandar cv","geolandar x-cv","parada","crosscontact"]): return "Highway", "truck all-season"
        if any(k in l for k in ["pilot sport","g-force","super sport","radial t/a","elite-force","advan","g-max","extremecontact"]):
            return "Performance", "performance" + (" all-season" if "all-season" in l or "a/s" in l or "comp-2" in l or "dws" in l or "as07" in l else "")
        if any(k in l for k in ["ultra grip","wintercommand","winter access","snow claw"]):
            return "Winter", "winter" + (" truck" if any(k in l for k in [" suv"," lt","discoverer","endeavor"]) else " car")
        if any(k in l for k in [" at "," at-lt"," at/s"," at(","duratrac","trailrunner"," rt "," rt-"," m/t"," mt "," mt\n","boulder","stronghold","rugged trek","road+trail","s/t maxx","stt pro","evolution","fierce","all-terrain"," at\u00a0"]) or l.rstrip().endswith(" at") or l.rstrip().endswith(" mt") or " at (" in l:
            return "All-terrain", "truck all-terrain"
        if any(k in l for k in ["wrangler","discoverer","solarus ht","stratus ht","fortera","endeavor"," srx"]):
            return "Highway", "truck all-season"
        if any(k in l for k in ["eagle f1","supercar","supersport","exhilarate","rs-a","gt ii","zeon","cobra","edge sport","eagle sport"]):
            return "Performance", "performance" + (" all-season" if "all" in l and "season" in l or "all-season" in l else "")
        return "All-season", "all-season car"
    DESC = {"All-season":"Everyday all-season traction for cars and crossovers.","Winter":"Winter traction for snow, slush and cold pavement.","Performance":"Sport-minded grip and handling.","Highway":"Comfortable on-road tire for trucks and SUVs.","All-terrain":"Tread built for pavement, gravel and trails.","Trailer":"Heavy-duty tire for trailers."}
    cur = {slug(n): (br, n, t, c, d) for br, n, t, c, d in PRODUCTS}
    rows = list(cur.values())
    for line in open(ROOT / "data" / "catalog.txt"):
        n, _ = line.strip().split("|")
        if slug(n) in cur: continue
        t, c = classify(n)
        br = "Kelly" if n.startswith(("Kelly","Safari")) else "Cooper" if n.startswith(("Discoverer","Cobra","Evolution")) else "Goodyear"
        rows.append((br, n[6:] if n.startswith("Kelly ") else n, t, c, DESC[t]))
    X = {}
    for e in json.loads((ROOT / "data" / "catalog2.json").read_text()):
        t, c = classify(e["brand"] + " " + e["name"] if False else e["name"])
        rows.append((e["brand"], e["name"], t, c, DESC[t]))
        X[slug(e["brand"] + " " + e["name"])] = " ".join(e["sizes"])
    from itertools import zip_longest
    _by = {}
    for r in rows: _by.setdefault(r[0], []).append(r)
    rows = [r for grp in zip_longest(*_by.values()) for r in grp if r]
    SIZES = json.loads((ROOT / "data" / "sizes.json").read_text())
    IDS = {slug(l.split("|")[0]): l.strip().split("|")[1].split("_")[-1] for l in open(ROOT / "data" / "catalog.txt")}
    def card(br, n, t, c, d):
        key = slug(br + " " + n)
        sz = " " + (X[key] if key in X else SIZES.get(IDS.get(slug(n), ""), "")) + " "
        img = key if key in X else slug(n) if (ROOT / "assets/photos/tires" / (slug(n) + ".webp")).exists() else key
        return f'<article class="prod" data-cats="{c}" data-name="{(br+" "+n).lower()}" data-sizes="{sz}"><div class="prod__img"><img src="assets/photos/tires/{img}.webp" alt="{br} {n} tire" width="520" height="390" loading="lazy"><span class="prod__tag">{t}</span></div><div class="prod__body"><p class="prod__brand">{br}</p><h3>{n}</h3><p>{d}</p><a class="card__more" href="index.html?service=tires&amp;model={(br+" "+n).replace(" ","+").replace("&","%26")}#quote">Inquire &rarr;</a></div></article>'
    prods = "\n".join(card(*r) for r in rows)
    NTIRES = len(rows)
    types = "\n".join(f'<a class="ttype reveal" href="index.html?service=tires&amp;type={t.lower().replace(" ","-")}#quote"><span class="ttype__no">0{i}</span><h3>{t}</h3><p>{d}</p><small>Best for: {f}</small><span class="card__more">Get a quote &rarr;</span></a>' for i,(t,d,f) in enumerate(TYPES,1))
    parts = "".join(f'<div><b>{a}</b><span>{c}</span></div>' for a,c in SIZE_PARTS)
    svc = "".join(f"<li>{x}</li>" for x in TIRE_SERVICES)
    page = head("Tires in Westland, MI", desc, "tires.html", f'<script type="application/ld+json">{fq}</script>') + '<body class="sub">\n' + nav(True) + f'''
<section class="thero">
  <div class="thero__photo" aria-hidden="true"></div>
  <div class="wrap thero__in">
    <p class="crumbs"><a href="index.html">Home</a> / Tires</p>
    <p class="kicker">Tire shop &middot; Westland, MI</p>
    <h1>Find the right tires for <em>your ride.</em></h1>
    <p class="lede">Goodyear, Michelin, Continental, Yokohama and more, installed right here. Browse the tires below or tell us your size and we will get you a straight price.</p>
    {FINDER}
  </div>
</section>

<section class="section" id="lineup">
  <div class="wrap">
    <header class="sec-head reveal"><p class="kicker">The lineup</p><h2>Shop the lineup.</h2><p>Browse {NTIRES} tires from Goodyear, Michelin, BFGoodrich, Continental, Yokohama, General, Cooper and Kelly. Search by name or filter by type, then ask us about your size and price.</p><p class="prods__display">These are just some of the tires on display. We can get many more, so call or send an inquiry for any tire you do not see here.</p></header>
    <div class="results" id="results" hidden><p id="resultsText"></p><a class="results__clear" href="tires.html#lineup">Clear</a></div>
    <div class="finder-bar reveal"><input id="tsearch" type="search" placeholder="Search tires, like Assurance or DuraTrac" aria-label="Search tires"></div>
    <div class="chips reveal" role="group" aria-label="Filter tires">{chips}</div>
    <div class="prods" id="prods">{prods}</div>
    <p class="prods__count" id="pcount" aria-live="polite"></p>
    <div class="prods__more"><button type="button" class="btn btn--ghost" id="pmore">Show more tires</button></div>
    <p class="prods__note reveal">Do not see yours? These are only the tires on display. Call or send an inquiry and we can get you most tires from the major brands.</p>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap split">
    <div class="split__text reveal">
      <p class="kicker">Brands</p>
      <h2>Name brands, fitted properly.</h2>
      <p>Goodyear, Michelin, BFGoodrich, Continental, Yokohama, General, Cooper and Kelly tires, fitted by people who know them. Tell us your budget and how you drive, and we will show you good, better and best options.</p>
      <div class="brands"><span>Goodyear</span><span>Michelin</span><span>BFGoodrich</span><span>Continental</span><span>Yokohama</span><span>General</span><span>Cooper</span><span>Kelly</span></div>
      <a class="btn btn--solid" href="tel:{TEL}">{PH} Ask what is in stock</a>
    </div>
    <div class="shot reveal"><div class="shot__img" data-photo="shop-counter.jpg"></div></div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="split__text reveal">
      <p class="kicker">Installed right</p>
      <h2>Every tire job includes the details.</h2>
      <p>Buying the tire is half the job. Here is what we handle so it drives right from the first mile.</p>
      <ul class="ticks">{svc}</ul>
    </div>
    <div class="sizeguide reveal">
      <h3>How to read your tire size</h3>
      <p class="sizeguide__code">225 / 65 R17</p>
      <div class="sizeguide__parts">{parts}</div>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="wrap faq">
    <div class="reveal"><p class="kicker">Questions</p><h2>Tires: common questions.</h2></div>
    <div class="faq__list reveal">{faq_html(TIRE_FAQS)}</div>
  </div>
</section>
''' + cta("tires") + foot()
    (ROOT / "tires.html").write_text(page)

for s in SERVICES: service_page(s)
tires_page()
index_page()
print("built index +", len(SERVICES), "service pages")
