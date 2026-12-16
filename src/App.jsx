import { useEffect, useState } from 'react'
import { DRIBBBLE, BEHANCE, PROJECTS, JOBS, EDUCATION, SERVICES, PLANS, BENEFITS, TESTIMONIALS } from './data.js'

const img = (name) => `${import.meta.env.BASE_URL}img/${name}.jpg`

const PROFILE = [
  ['role', '"Product Designer"'], ['company', '"ICT Bangladesh"'], ['location', '"Dhaka, Bangladesh"'],
  ['focus', '["UX Research", "UX Audit", "UI Design"]'], ['platforms', '["Web", "Mobile", "SaaS"]'],
  ['tools', '["Figma", "FigJam", "Miro"]'], ['languages', '["Bangla", "English"]'],
]
const STEPS = [
  ['research', '"users", "business goals"'], ['audit', '"journeys", "funnels"'], ['wireframe', '"user flows"'],
  ['prototype', '"high-fidelity UI"'], ['test', '"usability"'], ['handoff', '"developer-ready"'],
]
const WORDS = ['Pixel Precision', 'Digital Craft', 'Human Centric', 'Logic & Magic']
const NAV = ['Work', 'About', 'Experience', 'Education', 'Services', 'Pricing', 'Benefits']

const Out = ({ href, className, children }) => (
  <a href={href} className={className} target="_blank" rel="noopener">{children}</a>
)
const Head = ({ tag, title, sub }) => (
  <>
    <span className="tag">{tag}</span>
    <h2>{title}</h2>
    {sub && <p className="sub">{sub}</p>}
  </>
)
const List = ({ items }) => <ul>{items.map((i) => <li key={i}>{i}</li>)}</ul>
const Dots = () => <div className="bar"><i /><i /><i /></div>

function useReveal() {
  useEffect(() => {
    if (!('IntersectionObserver' in window)) return
    const root = document.documentElement
    const io = new IntersectionObserver((entries) => entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target) }
    }), { threshold: 0.1 })
    document.querySelectorAll('.rv').forEach((el) => io.observe(el))
    root.classList.add('js')
    return () => { io.disconnect(); root.classList.remove('js') }
  }, [])
}

function Header() {
  const [open, setOpen] = useState(false)
  const links = TESTIMONIALS.length ? [...NAV, 'Testimonials'] : NAV
  return (
    <header>
      <div className="wrap nav">
        <a className="logo" href="#top">Nahidul Islam</a>
        <button className="menu" aria-expanded={open} onClick={() => setOpen(!open)}>MENU</button>
        <nav className={open ? 'open' : ''} onClick={() => setOpen(false)}>
          {links.map((l) => <a key={l} href={`#${l.toLowerCase()}`}>{l}</a>)}
        </nav>
        <Out href={DRIBBBLE} className="btn hire">HIRE ME</Out>
      </div>
    </header>
  )
}

const Hero = () => (
  <section className="wrap hero">
    <div className="intro">
      <span className="tag">v2.0 LIVE</span>
      <h1>UI/UX Designer<br />&amp; Web Designer</h1>
      <p className="lead">From wireframes to polished pixels. I turn complex problems into intuitive, human-centred digital experiences.</p>
      <div className="btns"><a className="btn solid" href="#work">VIEW WORK</a><Out href={DRIBBBLE} className="btn">BOOK CALL</Out></div>
      <div className="meta"><span>[ LOC: BANGLADESH ]</span><span>[ FOCUS: WEB · MOBILE · UI ]</span></div>
    </div>
    <div className="frame">
      <Dots />
      <div className="code">
        <p><i>function</i> design(problem) {'{'}</p>
        {STEPS.map(([k, v]) => <p key={k}><span>{k}</span>(<b>{v}</b>);</p>)}
        <p>{'}'}</p>
      </div>
    </div>
  </section>
)

const Work = () => (
  <section id="work" className="wrap">
    <div className="row">
      <div><Head tag="PROJECTS" title="Selected Works" sub="// A collection of websites, dashboards and mobile app designs." /></div>
      <div className="btns"><Out href={DRIBBBLE} className="btn">DRIBBBLE ↗</Out><Out href={BEHANCE} className="btn">BEHANCE ↗</Out></div>
    </div>
    <div className="grid two">
      {PROJECTS.map(([image, title, text, kind, url]) => (
        <Out key={title} href={url} className="card">
          <Dots />
          <div className="shot"><img src={img(image)} alt={title} /></div>
          <div className="body"><h3>{title}</h3><p>{text}</p></div>
          <div className="foot"><span className="kind">{kind}</span><b>VIEW PROJECT →</b></div>
        </Out>
      ))}
    </div>
  </section>
)

const Marquee = () => (
  <div className="marquee" aria-hidden="true">
    {[0, 1].map((n) => (
      <div key={n}>{[...WORDS, ...WORDS, ...WORDS].map((w, i) => <span key={i}>{w}</span>)}</div>
    ))}
  </div>
)

const About = () => (
  <section id="about" className="wrap split">
    <div>
      <Head tag="WHO AM I" title="Hey, I'm Nahidul." />
      <p className="lead">I'm a UI/UX and web designer from Bangladesh, and a lifelong learner. I design websites, dashboards and mobile apps that balance usability with aesthetics.</p>
      <p className="lead">I care about the details, from the first wireframe to the final pixel. Open to collaborations and new projects.</p>
      <div className="stats">
        <div><b>Web</b><small>&amp; MOBILE DESIGN</small></div>
        <div><b>UI/UX</b><small>FOCUS</small></div>
      </div>
    </div>
    <div className="portrait rv">
      <Dots />
      <div className="code">
        <p><i>const</i> nahidul = {'{'}</p>
        {PROFILE.map(([k, v]) => <p key={k}><span>{k}</span>: <b>{v}</b>,</p>)}
        <p>{'};'}</p>
      </div>
      <div className="status">
        <div><small>STATUS</small><b>FREELANCE</b></div>
        <div className="soc"><Out href={DRIBBBLE}>Dribbble</Out><Out href={BEHANCE}>Behance</Out></div>
      </div>
    </div>
  </section>
)

const Career = () => (
  <>
    <section id="experience" className="wrap">
      <Head tag="CAREER" title="Work Experience" />
      <div className="grid two">
        {JOBS.map(([period, role, company, place, text]) => (
          <div key={company} className="ben job rv"><small>{period}</small><h3>{role}</h3><em>{company} · {place}</em><p>{text}</p></div>
        ))}
      </div>
    </section>
    <section id="education" className="wrap">
      <Head tag="BACKGROUND" title="Education & Training" />
      <div className="grid three">
        {EDUCATION.map(([period, degree, place]) => (
          <div key={degree} className="ben rv"><small>{period}</small><h3>{degree}</h3><p>{place}</p></div>
        ))}
      </div>
    </section>
  </>
)

const Services = () => (
  <section id="services" className="wrap split">
    <div className="sticky">
      <Head tag="SERVICES" title={<>Design That Solves<br />Real Problems</>} sub="Not just pixels. Product design grounded in user insight and business impact." />
    </div>
    <div>
      {SERVICES.map(([title, text, items], n) => (
        <div key={title} className="svc rv" style={{ top: 96 + n * 18 }}><em>0{n + 1} /</em><h3>{title}</h3><p>{text}</p><List items={items} /></div>
      ))}
    </div>
  </section>
)

const Pricing = () => (
  <section id="pricing" className="wrap">
    <Head tag="LET'S TALK NUMBERS" title="Flexible Pricing Models" sub="Simple engagement models. Pick what fits your product stage." />
    <div className="grid three">
      {PLANS.map(([name, text, items, action]) => (
        <div key={name} className="plan rv"><span className="tag">{name}</span><div className="price">Custom quote</div><p>{text}</p><List items={items} /><Out href={DRIBBBLE} className="btn">{action}</Out></div>
      ))}
    </div>
  </section>
)

const Benefits = () => (
  <section id="benefits" className="wrap">
    <Head tag="BENEFITS" title="Why Clients Trust The Process" />
    <div className="grid three">
      {BENEFITS.map(([title, text]) => <div key={title} className="ben rv"><i /><h3>{title}</h3><p>{text}</p></div>)}
    </div>
  </section>
)

const Testimonials = () => TESTIMONIALS.length > 0 && (
  <section id="testimonials" className="wrap">
    <Head tag="SOCIAL PROOF" title="Don't take my word for it." />
    <div className="grid three">
      {TESTIMONIALS.map(([tag, quote, name, role]) => (
        <div key={name} className="ben rv"><span className="tag">{tag}</span><p>{quote}</p><h3>{name}</h3><p>{role}</p></div>
      ))}
    </div>
  </section>
)

const Contact = () => (
  <section className="wrap">
    <div className="cta rv">
      <div><h2>Have a project in mind?</h2><p>Designing systems for scale. Interfaces built for production.</p><Out href={DRIBBBLE} className="btn solid">BOOK A CALL</Out></div>
      <p className="links"><Out href={DRIBBBLE}>Dribbble</Out><Out href={BEHANCE}>Behance</Out></p>
    </div>
  </section>
)

export default function App() {
  useReveal()
  return (
    <>
      <Header />
      <main id="top">
        <Hero /><Work /><Marquee /><About /><Career /><Services /><Pricing /><Benefits /><Testimonials /><Contact />
      </main>
      <div className="giant" aria-hidden="true">NAHIDUL</div>
    </>
  )
}
