import { useEffect, useState } from "react";
import { Code, Doc, GitHub, Globe, LinkedIn, Mail, Play, Telegram } from "./icons.jsx";

const API = `${import.meta.env.BASE_URL}api/profile/`;
const SECTIONS = [
  ["about", "About"],
  ["impact", "Impact"],
  ["experience", "Experience"],
  ["products", "Products"],
  ["how", "How I work"],
];
const ext = { target: "_blank", rel: "noopener" };

function Rich({ text }) {
  return text.split(/(\*\*[^*]+\*\*)/g).map((part, i) =>
    part.startsWith("**") && part.endsWith("**") ? <b key={i}>{part.slice(2, -2)}</b> : part,
  );
}

function useProfile() {
  const [state, setState] = useState({ data: null, error: null });
  useEffect(() => {
    const ctrl = new AbortController();
    fetch(API, { signal: ctrl.signal })
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(`HTTP ${r.status}`))))
      .then((data) => setState({ data, error: null }))
      .catch((error) => error.name !== "AbortError" && setState({ data: null, error }));
    return () => ctrl.abort();
  }, []);
  return state;
}

function useScrollSpy(ids, ready) {
  const [active, setActive] = useState(ids[0]);
  useEffect(() => {
    if (!ready) return;
    const onScroll = () => {
      let current = ids[0];
      for (const id of ids) {
        const el = document.getElementById(id);
        if (el && el.getBoundingClientRect().top <= window.innerHeight * 0.3) current = id;
      }
      if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) current = ids[ids.length - 1];
      setActive(current);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, [ids, ready]);
  return active;
}

function Chips({ items }) {
  return (
    <div className="chips">
      {items.map((c) => (
        <span key={c}>{c}</span>
      ))}
    </div>
  );
}

function ContactButtons({ p }) {
  return (
    <div className="cta">
      <a className="btn pri" href={p.telegram} {...ext}><Telegram />Message on Telegram</a>
      {p.resume_url && <a className="btn" href={p.resume_url} {...ext}><Doc />Résumé</a>}
      <a className="btn" href={`mailto:${p.email}`}><Mail />Email</a>
    </div>
  );
}

function Sidebar({ p, active }) {
  const socials = [
    ["GitHub", p.github, <GitHub />],
    ["LinkedIn", p.linkedin, <LinkedIn />],
    ["Telegram", p.telegram, <Telegram />],
    ["Email", `mailto:${p.email}`, <Mail />],
  ].filter(([, url]) => url);
  return (
    <aside>
      <div className="me">
        <img src={`${import.meta.env.BASE_URL}${p.photo}`} alt={p.name} width="64" height="64" />
        {p.status && <span className="open"><i />{p.status}</span>}
      </div>
      <h1>{p.name}</h1>
      <div className="role">{p.role}</div>
      <p className="tag">{p.tagline}</p>
      <nav className="toc">
        {SECTIONS.map(([id, label]) => (
          <a key={id} href={`#${id}`} className={active === id ? "on" : ""}>{label}</a>
        ))}
      </nav>
      <ContactButtons p={p} />
      <div className="soc">
        {socials.map(([name, url, icon]) => (
          <a key={name} href={url} aria-label={name} title={name} {...(url.startsWith("http") ? ext : {})}>{icon}</a>
        ))}
      </div>
    </aside>
  );
}

function Section({ id, title, children, className = "" }) {
  return (
    <section id={id} className={className}>
      {title && <h2 className="sh">{title}</h2>}
      {children}
    </section>
  );
}

function Product({ item }) {
  const main = item.bot_url || item.repo_url;
  return (
    <div className="it">
      <div className="thumb">
        {item.emoji}
        <small className={item.is_live ? "live" : ""}>{item.is_live ? "● Live" : "Internal"}</small>
      </div>
      <div>
        <h3>{main ? <a href={main} {...ext}>{item.name}</a> : item.name}</h3>
        <p>{item.description}</p>
        {item.how_built && <p className="how">{item.how_built}</p>}
        <Chips items={item.tech} />
        <div className="links">
          {item.bot_url && <a href={item.bot_url} {...ext}><Play />Try it</a>}
          {item.site && <a href={item.site} {...ext}><Globe />{item.site.includes("/api/docs") ? "API docs" : "Website"}</a>}
          {item.repo_url && <a href={item.repo_url} {...ext}><Code />Code</a>}
        </div>
      </div>
    </div>
  );
}

export default function App() {
  const { data: p, error } = useProfile();
  const active = useScrollSpy(SECTIONS.map(([id]) => id), Boolean(p));

  if (error) return <div className="state">Couldn't load the page. Please refresh in a moment.</div>;
  if (!p) return <div className="state"><span className="spin" /></div>;

  return (
    <div className="wrap">
      <Sidebar p={p} active={active} />
      <main>
        <Section id="about" title="About" className="about">
          {p.about.map((para, i) => (
            <p key={i}><Rich text={para} /></p>
          ))}
        </Section>

        <Section id="impact" title="Impact">
          <div className="kpi">
            {p.metrics.map((m) => (
              <div key={m.label}>
                <b className={m.highlight ? "hl" : ""}>{m.value}</b>
                <span>{m.label}</span>
              </div>
            ))}
          </div>
        </Section>

        <Section id="experience" title="Experience">
          <div className="list">
            {p.experience.map((x) => (
              <div className="it" key={x.id}>
                <div className="when">{x.period}</div>
                <div>
                  <h3>{x.role} · {x.company}<small>{x.summary}</small></h3>
                  <ul>
                    {x.highlights.map((h, i) => (
                      <li key={i}><Rich text={h} /></li>
                    ))}
                  </ul>
                  <Chips items={x.tech} />
                </div>
              </div>
            ))}
          </div>
          {p.resume_url && <a className="res" href={p.resume_url} {...ext}>View full résumé ↗</a>}
        </Section>

        <Section id="products" title="Products">
          <div className="list">
            {p.products.map((item) => (
              <Product key={item.id} item={item} />
            ))}
          </div>
        </Section>

        <Section id="how" title="How I work">
          <div className="prin">
            {p.principles.map((x) => (
              <div key={x.title}>
                <h4><i>{x.icon}</i>{x.title}</h4>
                <p>{x.text}</p>
              </div>
            ))}
          </div>
        </Section>

        <Section id="contact">
          <div className="contact">
            <h2>{p.contact_title}</h2>
            <p>{p.contact_text}</p>
            <ContactButtons p={p} />
          </div>
        </Section>

        <footer>
          Built with <b>Django + DRF</b> (API and admin) and <b>React</b>, served by gunicorn and Nginx in Docker.{" "}
          <a href={`${import.meta.env.BASE_URL}api/docs/`} {...ext}>API docs</a> ·{" "}
          <a href={`${p.github.replace(/\/$/, "")}/Portfolio`} {...ext}>Source</a>
        </footer>
      </main>
    </div>
  );
}
