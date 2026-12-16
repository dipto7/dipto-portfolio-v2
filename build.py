# index.html banay: nicher data bodlan, tarpor `python build.py`
from html import escape as h
DRIBBBLE = "https://dribbble.com/nahidulislam17"
BEHANCE = "https://www.behance.net/nahidulislam_17"
S = "https://dribbble.com/shots/"

# (image, title, description, tag, link). Kono project Behance-e pathate chaile link bodle din.
PROJECTS = [
 ("p1","OBSIDN","Men's leather goods and sunglasses e-commerce website with a bold, high-contrast look.","E-COMMERCE",S+"27950021-OBSIDN-Men-s-Leather-Goods-Sunglasses-E-commerce-Website"),
 ("p2","Careskn","Botanical skincare e-commerce website with a soft, calm visual language.","WEB DESIGN",S+"27937408-Careskn-Botanical-Skincare-E-commerce-Website"),
 ("p3","Academic Platform","Teacher dashboard designed with a human-centred design approach.","DASHBOARD",S+"27752850-Academic-Platform-Dashboard-HCD-Approach"),
 ("p4","Luxury Travel","Travel and destination discovery landing page section.","LANDING PAGE",S+"27737187-Luxury-Travel-Destination-Discovery-UI-Landing-Page-Section"),
 ("p7","Vision Analytics","Dark mode admin dashboard for traffic, users and devices.","DASHBOARD",S+"27457353-Vision-Analytics-Dashboard-Dark-Mode-Admin-Design"),
 ("p8","Taskora","Landing page for an AI productivity SaaS workspace.","SAAS",S+"27416902-Taskora-AI-Productivity-SaaS-Landing-Page"),
]
# Ashol client feedback pele ekhane din: ("TAG", "quote", "Name", "Role @ Company"). Khali thakle section lukano thake.
TESTIMONIALS = []

SERVICES = [
 ("Product Design","Defining the what and why before the how, so the product solves the right problem.",["Competitor Analysis","User Research","User Flows","Design Review"]),
 ("UI / Visual Design","Clean, consistent interfaces that build trust and make handoff easy.",["High-Fidelity Mockups","Design Systems","Web & Landing Pages","Developer Handoff"]),
 ("Mobile App Design","Intuitive mobile experiences, from wireframe to polished prototype.",["Information Architecture","Wireframing","Interactive Prototyping","Usability Testing"]),
 ("UX Audit & Research","Finding what confuses users through research and review, then deciding what to fix first.",["User Interviews & Surveys","Heuristic Evaluation","Usability & Accessibility Check","Actionable Report"]),
]
PLANS = [
 ("UX AUDIT","A focused review of your current product.",["Heuristic Evaluation","Accessibility Check","UI Polish Suggestions","Actionable Report"],"Book Audit"),
 ("PROJECT","End-to-end design for a website or app.",["User Flows & Wireframes","High-Fidelity UI","Interactive Prototype","Developer Handoff"],"Start Project"),
 ("MONTHLY","Ongoing design support for your team.",["Regular Check-ins","Design Requests","Design System Care","Handoff & QA"],"Get In Touch"),
]
BENEFITS = [
 ("Business-First Design","Decisions tied to your goals, not just aesthetics."),
 ("Modular Design Systems","Reusable components that keep things consistent and fast."),
 ("Developer-Ready Files","Auto-layout Figma files that are easy to hand off."),
 ("Empathy-Driven UX","Interfaces built around real user pain points."),
 ("Rapid Prototyping","Clickable prototypes to test ideas early."),
 ("Inclusive by Default","Readable contrast and accessible patterns for everyone."),
]

# (period, role, company, place, summary)
JOBS = [
 ("Aug 2025 – Present","Junior Product Designer","ICT Bangladesh","Dhaka","End-to-end web and mobile design for Buy.bd and Freelance.bd marketplaces: user flows, prototypes, user research and developer-ready UI."),
 ("Feb 2025 – Jul 2025","UI/UX Designer | Project Coordinator","Rokomari.com","Remote · Contractual","Built the Rokomari design system, designed an internal task management platform and ran UX/UI audits."),
 ("Dec 2023 – Jun 2025","UI/UX Designer","Signature Park","Remote","User-centred web and mobile interfaces, UX research, usability analysis and reusable design systems."),
 ("May 2022 – Apr 2023","Web Designer","Creative Shaper","Remote","Responsive websites, landing pages and digital marketing assets in Figma."),
]
# (period, degree, institute)
EDUCATION = [
 ("Ongoing","M.Sc. in Information and Communication Technology","Islamic University, Kushtia"),
 ("2023","B.Sc. in Computer Science and Engineering","Daffodil Institute of IT (DIIT), National University"),
 ("Training","UI/UX Design Course","Ostad"),
]

ext = 'target="_blank" rel="noopener"'
def a(url, text, cls=""): return f'<a class="{cls}" href="{url}" {ext}>{text}</a>'
def head(tag, title, sub=""): return f'<span class="tag">{tag}</span><h2>{title}</h2>' + (f'<p class="sub">{sub}</p>' if sub else "")
def ul(items): return "<ul>" + "".join(f"<li>{h(i)}</li>" for i in items) + "</ul>"
dots = '<div class="bar"><i></i><i></i><i></i></div>'

cards = "".join(f'<a class="card rv" href="{u}" {ext}>{dots}<div class="shot"><img src="img/{i}.png" alt="{h(t)}" loading="lazy"></div><div class="body"><h3>{h(t)}</h3><p>{h(d)}</p></div><div class="foot"><span class="kind">{g}</span><b>VIEW PROJECT →</b></div></a>' for i,t,d,g,u in PROJECTS)
services = "".join(f'<div class="svc rv" style="top:{96+n*18}px"><em>0{n+1} /</em><h3>{h(t)}</h3><p>{h(d)}</p>{ul(l)}</div>' for n,(t,d,l) in enumerate(SERVICES))
plans = "".join(f'<div class="plan rv"><span class="tag">{n}</span><div class="price">Custom quote</div><p>{d}</p>{ul(l)}{a(DRIBBBLE,c,"btn")}</div>' for n,d,l,c in PLANS)
benefits = "".join(f'<div class="ben rv"><i></i><h3>{t}</h3><p>{d}</p></div>' for t,d in BENEFITS)
quotes = ""
if TESTIMONIALS:
    quotes = '<section id="testimonials" class="wrap">' + head("SOCIAL PROOF","Don't take my word for it.") + '<div class="grid three">' + "".join(f'<div class="ben rv"><span class="tag">{h(g)}</span><p>{h(q)}</p><h3>{h(n)}</h3><p>{h(r)}</p></div>' for g,q,n,r in TESTIMONIALS) + '</div></section>'
profile = [("role",'"Product Designer"'),("company",'"ICT Bangladesh"'),("location",'"Dhaka, Bangladesh"'),("focus",'["UX Research", "UX Audit", "UI Design"]'),("platforms",'["Web", "Mobile", "SaaS"]'),("tools",'["Figma", "FigJam", "Miro"]'),("languages",'["Bangla", "English"]')]
rows = "".join(f'<p><span>{k}</span>: <b>{h(v)}</b>,</p>' for k,v in profile)
jobs = "".join(f'<div class="ben job rv"><small>{h(p)}</small><h3>{h(r)}</h3><em>{h(c)} · {h(w)}</em><p>{h(d)}</p></div>' for p,r,c,w,d in JOBS)
edu = "".join(f'<div class="ben rv"><small>{h(p)}</small><h3>{h(d)}</h3><p>{h(i)}</p></div>' for p,d,i in EDUCATION)
steps = "".join(f'<p><span>{k}</span>(<b>{v}</b>);</p>' for k,v in [("research",'"users", "business goals"'),("audit",'"journeys", "funnels"'),("wireframe",'"user flows"'),("prototype",'"high-fidelity UI"'),("test",'"usability"'),("handoff",'"developer-ready"')])
words = "".join(f"<span>{w}</span>" for w in ["Pixel Precision","Digital Craft","Human Centric","Logic &amp; Magic"]*3)
tlink = '<a href="#testimonials">Testimonials</a>' if TESTIMONIALS else ""

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Nahidul Islam — UI/UX Designer</title>
<meta name="description" content="Portfolio of Nahidul Islam, UI/UX and web designer from Bangladesh.">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 32 32%27><rect width=%2732%27 height=%2732%27 fill=%27%23ff5500%27/><text x=%2716%27 y=%2722%27 font-size=%2716%27 text-anchor=%27middle%27 font-family=%27monospace%27>NI</text></svg>">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&family=JetBrains+Mono:wght@400;700&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css"></head><body>
<header><div class="wrap nav"><a class="logo" href="#top">// &nbsp;PORTFOLIO_V2</a>
<button class="menu" aria-label="Menu">MENU</button>
<nav><a href="#work">Work</a><a href="#about">About</a><a href="#experience">Experience</a><a href="#education">Education</a><a href="#services">Services</a><a href="#pricing">Pricing</a><a href="#benefits">Benefits</a>{tlink}</nav>
{a(DRIBBBLE,"HIRE ME","btn hire")}</div></header>
<main id="top">
<section class="wrap hero"><div class="intro"><span class="tag">v2.0 LIVE</span><h1>UI/UX Designer<br>&amp; Web Designer</h1>
<p class="lead">From wireframes to polished pixels. I turn complex problems into intuitive, human-centred digital experiences.</p>
<div class="btns"><a class="btn solid" href="#work">VIEW WORK</a>{a(DRIBBBLE,"BOOK CALL","btn")}</div>
<div class="meta"><span>[ LOC: BANGLADESH ]</span><span>[ FOCUS: WEB · MOBILE · UI ]</span></div></div>
<div class="frame">{dots}<div class="code"><p><i>function</i> design(problem) {{</p>{steps}<p>}}</p></div></div></section>

<section id="work" class="wrap"><div class="row"><div>{head("PROJECTS","Selected Works","// A collection of websites, dashboards and mobile app designs.")}</div>
<div class="btns">{a(DRIBBBLE,"DRIBBBLE ↗","btn")}{a(BEHANCE,"BEHANCE ↗","btn")}</div></div><div class="grid two">{cards}</div></section>

<div class="marquee" aria-hidden="true"><div>{words}</div><div>{words}</div></div>

<section id="about" class="wrap split"><div>{head("WHO AM I","Hey, I'm Nahidul.")}
<p class="lead">I'm a UI/UX and web designer from Bangladesh, and a lifelong learner. I design websites, dashboards and mobile apps that balance usability with aesthetics.</p>
<p class="lead">I care about the details, from the first wireframe to the final pixel. Open to collaborations and new projects.</p>
<div class="stats"><div><b>Web</b><small>&amp; MOBILE DESIGN</small></div><div><b>UI/UX</b><small>FOCUS</small></div></div></div>
<div class="portrait rv">{dots}<div class="code"><p><i>const</i> nahidul = {{</p>{rows}<p>}};</p></div><div class="status"><div><small>STATUS</small><b>FREELANCE</b></div><div class="soc">{a(DRIBBBLE,"Dribbble")}{a(BEHANCE,"Behance")}</div></div></div></section>

<section id="experience" class="wrap">{head("CAREER","Work Experience")}<div class="grid two">{jobs}</div></section>

<section id="education" class="wrap">{head("BACKGROUND","Education &amp; Training")}<div class="grid three">{edu}</div></section>

<section id="services" class="wrap split"><div class="sticky">{head("SERVICES","Design That Solves<br>Real Problems","Not just pixels. Product design grounded in user insight and business impact.")}</div><div>{services}</div></section>

<section id="pricing" class="wrap">{head("LET'S TALK NUMBERS","Flexible Pricing Models","Simple engagement models. Pick what fits your product stage.")}<div class="grid three">{plans}</div></section>

<section id="benefits" class="wrap">{head("BENEFITS","Why Clients Trust The Process")}<div class="grid three">{benefits}</div></section>
{quotes}
<section class="wrap"><div class="cta rv"><div><h2>Have a project in mind?</h2><p>Designing systems for scale. Interfaces built for production.</p>{a(DRIBBBLE,"BOOK A CALL","btn solid")}</div>
<p class="links">{a(DRIBBBLE,"Dribbble")}{a(BEHANCE,"Behance")}</p></div></section>
</main><div class="giant" aria-hidden="true">PORTFOLIO</div>
<script src="main.js"></script></body></html>'''
open("index.html","w",encoding="utf-8").write(page)
