"""Builds the NeedCalls site.
python3 -I build.py  ->  writes ../site/*.html (real multi-page site) and ../preview/index.html (single-file preview)."""
import os,re,base64,hashlib,sys,html
SRC=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(SRC); SITE=ROOT+'/site'; PREV=ROOT+'/preview'
sys.path.insert(0,SRC)
from services_data import SERVICES
from visuals import V
from industries_data import INDUSTRIES
from pages_legal import compliance_main,terms_main,privacy_main
DOMAIN='https://needcalls.com/'
SVC={x['slug']:x for x in SERVICES}
rd=lambda n: open(f'{SRC}/{n}').read()
def I(n,s=18): return f'<svg width="{s}" height="{s}" aria-hidden="true"><use href="#i-{n}"/></svg>'
css=open(SITE+'/assets/site.css').read(); ver=hashlib.md5(css.encode()).hexdigest()[:8]
TOPBAR='<a class="skip" href="#top">Skip to content</a><div class="topbar"><div class="in"><span>Live calls and leads for every vertical</span><nav aria-label="Contact"><a href="tel:+18668491152">'+I("phone",15)+'+1 (866) 849-1152</a><a class="em" href="mailto:Info@needcalls.com">'+I("mail",15)+'Info@needcalls.com</a></nav></div></div>'
def header(active):
    dd=''.join(f'<a href="{s["file"]}"><span class="ic">{I(s["icon"],18)}</span><span><b>{s["name"]}</b>{s["short"]}</span></a>' for s in SERVICES)
    cur=lambda k:' aria-current="page"' if k==active else ''
    mob=''.join(f'<a href="{s["file"]}">{s["name"]}</a>' for s in SERVICES)
    di=''.join(f'<a href="{d["file"]}"><span class="ic">{I(d["icon"],16)}</span><b>{d["name"]}</b></a>' for d in INDUSTRIES)
    return f'''<header id="hdr">
  <div class="nav">
    <a class="brand" href="index.html" aria-label="NeedCalls.com home"><img class="lg-l" src="assets/needcalls-logo.png" alt="NeedCalls.com" width="234" height="30"><img class="lg-d" src="assets/needcalls-logo-white.png" alt="" width="234" height="30"></a>
    <nav class="links" aria-label="Main">
      <a href="platform.html"{cur("platform")}>Platform</a><a href="how-it-works.html"{cur("how")}>How it works</a>
      <div class="dd"><a class="dd-t" href="services.html"{cur("services")}>Services {I("chev",14)}</a><div class="dd-m"><div class="dd-g">{dd}</div><a class="dd-all" href="services.html">Compare all services {I("arrow",16)}</a></div></div>
      <div class="dd"><a class="dd-t" href="industries.html"{cur("industries")}>Industries {I("chev",14)}</a><div class="dd-m wide"><div class="dd-g ig">{di}</div><a class="dd-all" href="industries.html">View all industries {I("arrow",16)}</a></div></div>
      <a href="compliance.html"{cur("compliance")}>Compliance</a>
    </nav>
    <div class="nav-r"><a class="login" href="https://portal.needcalls.com/login" aria-label="Customer log in">{I("user")}<span>Customer log in</span></a><a class="btn primary" href="index.html#form">Get live calls</a><button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobnav" aria-label="Menu"><i></i><i></i><i></i></button></div>
  </div>
  <div class="mob" id="mobnav" hidden>
    <a href="index.html">Home</a><a href="platform.html">Platform</a><a href="how-it-works.html">How it works</a>
    <span class="mob-h">Services</span><a href="services.html">All services</a>{mob}
    <span class="mob-h">Company</span><a href="industries.html">Industries</a><a href="compliance.html">Compliance</a><a href="https://portal.needcalls.com/login">Customer log in</a>
    <a class="btn primary" href="index.html#form" style="margin-top:10px">Get live calls</a>
  </div>
</header>'''
def footer():
    sv=''.join(f'<li><a href="{s["file"]}">{s["name"]}</a></li>' for s in SERVICES)
    fi=''.join(f'<li><a href="{d["file"]}">{d["name"]}</a></li>' for d in INDUSTRIES[:7])
    return f'''<footer>
  <div class="wrap">
    <div class="fgrid">
      <div><a class="brand" href="index.html" aria-label="NeedCalls.com home"><img src="assets/needcalls-logo-white.png" alt="NeedCalls.com" width="218" height="28"></a><p style="margin-top:18px;max-width:36ch">Live calls, web leads and local marketing for businesses in every vertical.</p></div>
      <div><h4>Services</h4><ul>{sv}<li><a href="services.html">All services</a></li></ul></div>
      <div><h4>Industries</h4><ul>{fi}<li><a href="industries.html">All industries</a></li></ul></div>
      <div><h4>Company</h4><ul><li><a href="platform.html">Platform</a></li><li><a href="how-it-works.html">How it works</a></li><li><a href="industries.html">Industries</a></li><li><a href="compliance.html">Compliance</a></li><li><a href="https://portal.needcalls.com/login">Customer log in</a></li></ul></div>
      <div><h4>Contact</h4><ul><li><a href="tel:+18668491152">+1 (866) 849-1152</a></li><li><a href="mailto:Info@needcalls.com">Info@needcalls.com</a></li><li><a href="index.html#form">Request a proposal</a></li></ul></div>
    </div>
    <div class="legal"><span>© <span id="yr">2026</span> NeedCalls.com. All rights reserved.</span><nav class="legal-l" aria-label="Legal"><a href="privacy.html">Privacy policy</a><a href="terms.html">Terms and conditions</a><a href="compliance.html#cp-consent">TCPA and consent</a></nav></div>
  </div>
</footer>'''
COMMON_JS='''{const h=document.getElementById('hdr');const f=()=>h.classList.toggle('sc',scrollY>8);addEventListener('scroll',f,{passive:true});f();
const b=h.querySelector('.menu-btn'),m=document.getElementById('mobnav');
b.addEventListener('click',()=>{const o=b.getAttribute('aria-expanded')!=='true';b.setAttribute('aria-expanded',o);m.hidden=!o});
m.addEventListener('click',e=>{if(e.target.closest('a')){b.setAttribute('aria-expanded','false');m.hidden=true}});
document.getElementById('yr').textContent=new Date().getFullYear();
document.addEventListener('click',e=>{const a=e.target.closest('[data-ind]');if(!a)return;try{sessionStorage.setItem('nc-ind',a.dataset.ind)}catch(_){}
  const s=document.getElementById('f-ind');if(s&&[...s.options].some(o=>o.value===a.dataset.ind)){s.value=a.dataset.ind;const f=s.closest('.fl');if(f)f.classList.remove('bad')}});}'''
def cta(title,text,ind=None,label="Get started"):
    di=f' data-ind="{ind}"' if ind else ''
    return f'''<section class="cta-band" id="contact">
  <div class="cta-box">
    <div><h2>{title}</h2><p>{text}</p>
      <div class="cta"><a class="btn white" href="index.html#form"{di}>{label} {I("arrow")}</a><a class="btn ghost" href="tel:+18668491152">Call +1 (866) 849-1152</a></div></div>
    <dl><div><dt>Call us</dt><dd><a href="tel:+18668491152">+1 (866) 849-1152</a></dd></div><div><dt>Email</dt><dd><a href="mailto:Info@needcalls.com">Info@needcalls.com</a></dd></div></dl>
  </div>
</section>'''
def service_main(s):
    inc=''.join(f'<div class="why"><span class="ic">{I(i,20)}</span><h3>{t}</h3><p>{d}</p></div>' for i,t,d in s["inc"])
    steps=''.join(f'<li class="svs"><span class="num">{k+1}</span><h3>{t}</h3><p>{d}</p></li>' for k,(t,d) in enumerate(s["steps"]))
    get=''.join(f'<li>{I("check")}{g}</li>' for g in s["get"])
    faq=''.join(f'<details{" open" if k==0 else ""}><summary>{q}<span aria-hidden="true">{I("chev")}</span></summary><p>{a}</p></details>' for k,(q,a) in enumerate(s["faq"]))
    rel=''.join(f'<a class="relc" href="{o["file"]}"><span class="ic">{I(o["icon"],20)}</span><b>{o["name"]}</b><span>{o["short"]}</span><em>Learn more {I("arrow",14)}</em></a>' for o in SERVICES if o is not s)
    checks=''.join(f'<li>{I("check")}{c}</li>' for c in s["checks"])
    return f'''<section class="sv-hero">
  <div class="wrap sv-hg">
    <div>
      <a class="crumb" href="services.html">Services</a>
      <span class="pill"><b>{s["cat"]}</b>{s["name"]}</span>
      <h1>{s["h1"]}</h1>
      <p class="lede">{s["lede"]}</p>
      <div class="cta"><a class="btn primary" href="index.html#form">Get started {I("arrow")}</a><a class="btn line" href="tel:+18668491152">{I("phone")}Call us</a></div>
      <ul class="checks">{checks}</ul>
    </div>
    <figure class="sv-fig">{V[s["slug"]]}<figcaption>Illustration</figcaption></figure>
  </div>
</section>
<section class="band">
  <div class="wrap">
    <div class="head c"><span class="eyebrow">What's included</span><h2>{s["inc_title"]}</h2><p class="lede">{s["inc_lede"]}</p></div>
    <div class="grid6">{inc}</div>
  </div>
</section>
<section class="band mist">
  <div class="wrap">
    <div class="head c"><span class="eyebrow">How it works</span><h2>Four steps to results</h2></div>
    <ol class="svsteps">{steps}</ol>
  </div>
</section>
<section class="band">
  <div class="wrap sv-two">
    <div><span class="eyebrow">Who it's for</span><h2>Built for businesses like yours</h2><p class="lede">{s["who"]}</p>
      <dl class="sv-facts"><div><dt>How you pay</dt><dd>{s["pay"]}</dd></div><div><dt>Best for</dt><dd>{s["best"]}</dd></div></dl></div>
    <div class="sv-get"><h3>What you get</h3><ul>{get}</ul><a class="btn white" href="index.html#form">Request a proposal {I("arrow")}</a></div>
  </div>
</section>
<section class="band mist">
  <div class="wrap faq-wrap">
    <div><span class="eyebrow">Questions</span><h2>{s["name"]} FAQ</h2><p class="lede">Still have questions? Call <a href="tel:+18668491152">+1 (866) 849-1152</a> or email <a href="mailto:Info@needcalls.com">Info@needcalls.com</a>.</p></div>
    <div class="faq">{faq}</div>
  </div>
</section>
<section class="band">
  <div class="wrap"><div class="head"><span class="eyebrow">More services</span><h2>Combine services for more growth</h2></div><div class="rel">{rel}</div></div>
</section>
{cta("Ready to get started with "+s["name"].lower()+"?","Tell us about your business and goals. We'll recommend the right plan and send a proposal.")}'''
def services_main():
    def card(s,big):
        get=''.join(f'<li>{I("check",16)}{g}</li>' for g in s["get"][:3])
        return f'''<a class="svx{' big' if big else ''}" href="{s["file"]}"><span class="ic">{I(s["icon"],22)}</span><span class="svx-pay">{s["pay"]}</span><h3>{s["name"]}</h3><p>{s["short"]}</p><ul>{get}</ul><em>Explore {s["name"] if s["name"].isupper() or s["name"].startswith("PPC") else s["name"].lower()} {I("arrow",16)}</em></a>'''
    a=''.join(card(s,True) for s in SERVICES[:2]); b=''.join(card(s,False) for s in SERVICES[2:])
    rows=''.join(f'<tr><td data-l="Service"><a href="{s["file"]}"><b>{s["name"]}</b></a></td><td data-l="How you pay">{s["pay"]}</td><td data-l="Who funds the ads">{"We do" if s["cat"]=="Pay for results" else "You, in your own account" if s["slug"]=="ppc" else "Not applicable"}</td><td data-l="Best for">{s["best"]}</td></tr>' for s in SERVICES)
    return f'''<section class="hw-hero">
  <div class="wrap"><div class="pf-intro">
    <span class="pill"><b>Services</b>Five ways to grow</span>
    <h1>Every way to make <em>your phone ring.</em></h1>
    <p class="lede">Buy live calls and web leads and pay only for results, or let us grow your own channels with SEO, paid search and local optimization. Use one service or combine them.</p>
    <div class="cta"><a class="btn primary" href="index.html#form">Get a recommendation {I("arrow")}</a><a class="btn line" href="#compare">Compare services</a></div>
  </div></div>
</section>
<section class="band">
  <div class="wrap">
    <div class="sv-grp"><div><span class="eyebrow">Pay for results</span><h2>We fund the marketing. You pay per lead.</h2></div><p class="lede">No ad budget and no management fees. You pay a set price for each qualified call or verified web lead we deliver.</p></div>
    <div class="svx-a">{a}</div>
    <div class="sv-grp" style="margin-top:clamp(56px,8vw,96px)"><div><span class="eyebrow">Grow your own channels</span><h2>Build visibility you own.</h2></div><p class="lede">Managed marketing services that grow your website, ad account and Google profile into steady sources of customers.</p></div>
    <div class="svx-b">{b}</div>
  </div>
</section>
<section class="band mist" id="compare">
  <div class="wrap">
    <div class="head c"><span class="eyebrow">Compare</span><h2>Which service is right for you?</h2><p class="lede">Not sure? Tell us your goals and we'll recommend a mix.</p></div>
    <div class="cmp"><table class="stack"><thead><tr><th>Service</th><th>How you pay</th><th>Who funds the ads</th><th>Best for</th></tr></thead><tbody>{rows}</tbody></table></div>
  </div>
</section>
{cta("Not sure where to start?","Tell us about your business and we'll recommend the right service, or combination, for your goals.")}'''
def homepage_services():
    a=''.join(f'''<a class="svx{' big dark' if k==0 else ' big'}" href="{s["file"]}"><span class="ic">{I(s["icon"],22)}</span><span class="svx-pay">{s["pay"]}</span><h3>{s["name"]}</h3><p>{s["short"]}</p><em>Learn more {I("arrow",16)}</em></a>''' for k,s in enumerate(SERVICES[:2]))
    b=''.join(f'''<a class="svx" href="{s["file"]}"><span class="ic">{I(s["icon"],22)}</span><span class="svx-pay">{s["pay"]}</span><h3>{s["name"]}</h3><p>{s["short"]}</p><em>Learn more {I("arrow",16)}</em></a>''' for s in SERVICES[2:])
    return f'''<section class="band mist" id="services">
  <div class="wrap">
    <div class="sv-grp"><div><span class="eyebrow">Services</span><h2>Five ways we grow your business</h2></div><p class="lede">Pay per result with live calls and web leads, or grow your own channels with SEO, PPC and local optimization. <a href="services.html">Compare all services</a>.</p></div>
    <div class="svx-a">{a}</div><div class="svx-b" style="margin-top:20px">{b}</div>
  </div>
</section>'''
def lc(t): return t if t in ('Medicare',) else t[0].lower()+t[1:]
def industry_main(d):
    nm=d["name"]; lo=lc(nm); f=f' data-ind="{nm}"'
    vis=f'''<div class="vx vx-ind">
  <div class="vx-card main"><div class="vx-row"><span class="vx-av big">{I(d["icon"],30)}</span><div><b>{nm}</b><span>Live campaign</span></div><span class="tag ok">Active</span></div>
    <div class="vx-feed"><div class="vx-row"><span class="vx-av">{I("phone",20)}</span><div><b>Incoming call</b><span>{d["camps"][0][0]}</span></div><span class="tag ok">Live</span></div>
    <div class="vx-row"><span class="vx-av alt">{I("mail",20)}</span><div><b>New web lead</b><span>{d["camps"][1][0]}</span></div><span class="tag">New</span></div></div></div>
  <div class="vx-chips">{''.join(f'<span>{I("check",14)}{q}</span>' for q in d["quals"][:3])}</div>
</div>'''
    camps=''.join(f'<div class="camp"><span class="ic">{I(d["icon"],20)}</span><h3>{t}</h3><p>{x}</p></div>' for t,x in d["camps"])
    quals=''.join(f'<li>{I("check")}{q}</li>' for q in d["quals"])
    opt=f'''<a class="svx big" href="pay-per-call.html"><span class="ic">{I("phone",22)}</span><span class="svx-pay">Pay per qualified call</span><h3>Live {lo} calls</h3><p>Callers are screened on your criteria, then transferred live to your team while they're ready to talk.</p><ul><li>{I("check",16)}Routed to your numbers in real time</li><li>{I("check",16)}Set your hours, territory and caps</li><li>{I("check",16)}Recordings in your portal</li></ul><em>About pay per call {I("arrow",16)}</em></a>
<a class="svx big" href="pay-per-web-lead.html"><span class="ic">{I("mail",22)}</span><span class="svx-pay">Pay per verified lead</span><h3>{nm} web leads</h3><p>Form submissions with verified contact details, delivered to your portal and CRM the moment they come in.</p><ul><li>{I("check",16)}Verified phone and email</li><li>{I("check",16)}Your custom questions answered</li><li>{I("check",16)}Sent straight to your CRM</li></ul><em>About pay per web lead {I("arrow",16)}</em></a>'''
    steps=[("Tell us what you want",f"Share your {lo} criteria, service area, hours and the volume you can handle."),("We build and fund it","We launch and pay for the marketing. There's no ad budget for you to manage."),("Calls and leads arrive","Qualified calls transfer live and web leads land in your portal and CRM."),("Pay for results","You pay only for the qualified calls and leads you receive, and adjust anytime.")]
    st=''.join(f'<li class="svs"><span class="num">{k+1}</span><h3>{t}</h3><p>{x}</p></li>' for k,(t,x) in enumerate(steps))
    order=d["svc"]+[k for k in ("seo","ppc","local-business-optimization") if k not in d["svc"]]
    svc=''.join(f'<a class="relc" href="{SVC[k]["file"]}"><span class="ic">{I(SVC[k]["icon"],20)}</span><b>{SVC[k]["name"]}</b><span>{SVC[k]["short"]}</span><em>Learn more {I("arrow",14)}</em></a>' for k in order)
    faqs=[(f"Can I buy both phone and web leads for {lo}?","Yes. You can buy live calls, web leads or both, and change the mix at any time."),
      ("Who pays for the advertising?","We do. We fund and manage the marketing. You pay only for the qualified calls or leads we deliver."),
      (f"How are {lo} leads screened?",f"Every call and lead is checked against the criteria you set, such as: {lc(d['quals'][0])} and {lc(d['quals'][1])}, before it reaches you."),
      d["fq"],("How do I get started?","Fill out the form or call +1 (866) 849-1152. We'll review your criteria, service area and volume goals, then send you a proposal.")]
    faq=''.join(f'<details{" open" if k==0 else ""}><summary>{q}<span aria-hidden="true">{I("chev")}</span></summary><p>{a}</p></details>' for k,(q,a) in enumerate(faqs))
    k=INDUSTRIES.index(d); rel=''.join(f'<a class="relc" href="{o["file"]}"><span class="ic">{I(o["icon"],20)}</span><b>{o["name"]}</b><span>{o["camps"][0][0]}, {o["camps"][1][0].lower() if not o["camps"][1][0].isupper() else o["camps"][1][0]} and more</span><em>Explore {I("arrow",14)}</em></a>' for o in (INDUSTRIES[(k+j)%len(INDUSTRIES)] for j in range(1,5)))
    return f'''<section class="sv-hero">
  <div class="wrap sv-hg">
    <div>
      <a class="crumb" href="industries.html">Industries</a>
      <span class="pill"><b>Industry</b>{nm}</span>
      <h1>{nm} leads <em>{d["tag"]}</em></h1>
      <p class="lede">{d["lede"]}</p>
      <div class="cta"><a class="btn primary" href="index.html#form"{f}>Get {lo} leads {I("arrow")}</a><a class="btn line" href="tel:+18668491152">{I("phone")}Call us</a></div>
      <ul class="checks"><li>{I("check")}Live calls and web leads</li><li>{I("check")}We fund the marketing</li><li>{I("check")}Pay only for qualified results</li></ul>
    </div>
    <figure class="sv-fig">{vis}<figcaption>Illustration</figcaption></figure>
  </div>
</section>
<section class="band">
  <div class="wrap">
    <div class="sv-grp"><div><span class="eyebrow">Campaigns</span><h2>{nm} campaigns we run</h2></div><p class="lede">Pick one campaign or several. Each one is targeted to your service area and screened to the customers you want.</p></div>
    <div class="camps">{camps}</div>
  </div>
</section>
<section class="band mist">
  <div class="wrap">
    <div class="head c"><span class="eyebrow">Lead types</span><h2>Phone leads, web leads or both</h2><p class="lede">Choose how you want to receive {lo} customers. Many buyers use both.</p></div>
    <div class="svx-a">{opt}</div>
  </div>
</section>
<section class="band">
  <div class="wrap sv-two">
    <div><span class="eyebrow">Qualification</span><h2>Screened before it reaches you</h2><p class="lede">{d["note"]}</p>
      <dl class="sv-facts"><div><dt>Who buys</dt><dd>{d["buyers"]}</dd></div><div><dt>How you pay</dt><dd>A set price per qualified call or verified lead, agreed before launch</dd></div></dl></div>
    <div class="sv-get"><h3>How we screen {lo} leads</h3><ul>{quals}</ul><a class="btn white" href="index.html#form"{f}>Set your criteria {I("arrow")}</a></div>
  </div>
</section>
<section class="band mist">
  <div class="wrap">
    <div class="head c"><span class="eyebrow">How it works</span><h2>From setup to your first {lo} lead</h2></div>
    <ol class="svsteps">{st}</ol>
  </div>
</section>
<section class="band">
  <div class="wrap"><div class="sv-grp"><div><span class="eyebrow">Marketing services</span><h2>Grow your own channels too</h2></div><p class="lede">Pair pay-per-lead with marketing that builds visibility you own. <a href="services.html">Compare all services</a>.</p></div><div class="rel r3">{svc}</div></div>
</section>
<section class="band mist">
  <div class="wrap faq-wrap">
    <div><span class="eyebrow">Questions</span><h2>{nm} leads FAQ</h2><p class="lede">Still have questions? Call <a href="tel:+18668491152">+1 (866) 849-1152</a> or email <a href="mailto:Info@needcalls.com">Info@needcalls.com</a>.</p></div>
    <div class="faq">{faq}</div>
  </div>
</section>
<section class="band">
  <div class="wrap"><div class="sv-grp"><div><span class="eyebrow">More industries</span><h2>Other verticals we serve</h2></div><p class="lede"><a href="industries.html">See all industries</a>.</p></div><div class="rel">{rel}</div></div>
</section>
{cta(f"Ready for more {lo} customers?","Tell us about your business, service area and goals. We'll build a campaign and send you a proposal.",nm,f"Get {lo} leads")}'''
def industries_main():
    cards=''.join(f'''<a class="indc" href="{d["file"]}"><span class="ic">{I(d["icon"],22)}</span><h3>{d["name"]}</h3><p>{d["lede"]}</p><div class="indc-t">{''.join(f'<span>{t}</span>' for t,_ in d["camps"][:3])}</div><em>Explore {lc(d["name"])} {I("arrow",16)}</em></a>''' for d in INDUSTRIES)
    why=''.join(f'<div class="why"><span class="ic">{I(i,20)}</span><h3>{t}</h3><p>{x}</p></div>' for i,t,x in [("dollar","We fund the marketing","We pay for and run the campaigns. You never manage an ad budget."),("filter","Screened to your rules","Every call and lead is checked against your criteria before it reaches you."),("phone","Phone, web or both","Take live calls, web leads or a mix, and change it as you grow.")])
    return f'''<section class="hw-hero">
  <div class="wrap"><div class="pf-intro">
    <span class="pill"><b>Industries</b>{len(INDUSTRIES)} verticals and growing</span>
    <h1>Live calls and leads for <em>every vertical.</em></h1>
    <p class="lede">If your customers pick up the phone before they buy, we can build a campaign for you. Explore the industries we work in, or ask us about yours.</p>
    <div class="cta"><a class="btn primary" href="index.html#form">Get live calls {I("arrow")}</a><a class="btn line" href="tel:+18668491152">{I("phone")}Call us</a></div>
  </div></div>
</section>
<section class="band">
  <div class="wrap">
    <div class="sv-grp"><div><span class="eyebrow">Industries</span><h2>Choose your industry</h2></div><p class="lede">Each industry has its own campaigns, screening rules and lead options. Select one to see the details.</p></div>
    <div class="indg">{cards}</div>
  </div>
</section>
<section class="band mist">
  <div class="wrap">
    <div class="head c"><span class="eyebrow">Every vertical</span><h2>The same simple model in every industry</h2></div>
    <div class="grid6">{why}</div>
  </div>
</section>
{cta("Don't see your industry?","We build campaigns for virtually any vertical where customers call before they buy. Tell us about yours and we'll let you know what's possible.")}'''
# page list: (file, view id, active nav, title, main html, script)
home=rd('main-home.html'); a=home.index('<section class="band mist" id="services">'); b=home.index('</section>',a)+10
home=home[:a]+homepage_services()+home[b:]
HJS=rd('script-home.js').replace('__IND_HREF__',str([d["file"] for d in INDUSTRIES]))
PAGES=[("index.html","home","","NeedCalls | Live calls and leads for every vertical",home,HJS),
 ("platform.html","platform","platform","NeedCalls platform",rd('main-platform.html'),rd('script-platform.js')),
 ("how-it-works.html","how-it-works","how","How NeedCalls works",rd('main-how.html'),rd('script-how.js')),
 ("services.html","all-services","services","NeedCalls services",services_main(),"")]+[
 (s["file"],s["slug"],"services",f'{s["name"]} | NeedCalls',service_main(s),"") for s in SERVICES]+[
 ("industries.html","all-industries","industries","Industries | NeedCalls",industries_main(),"")]+[
 (d["file"],d["slug"],"industries",f'{d["name"]} leads | NeedCalls',industry_main(d),"") for d in INDUSTRIES]+[
 ("compliance.html","compliance","compliance","Compliance | NeedCalls",compliance_main(cta("Questions about compliance?","Talk to our team about consent, Do Not Call, recording or the standards for your vertical.")),""),
 ("terms.html","terms","","Terms and Conditions | NeedCalls",terms_main(),""),
 ("privacy.html","privacy","","Privacy Policy | NeedCalls",privacy_main(),"")]
DESC={"index.html":"Live phone calls and web leads for every vertical. We fund the marketing, screen every lead and you pay only for qualified results.",
 "platform.html":"Watch every call and lead arrive live in your own NeedCalls customer portal, with recordings and real-time delivery to your CRM.",
 "how-it-works.html":"How NeedCalls works: we run and pay for the marketing, screen every caller and lead, and you pay only per qualified call or web lead.",
 "services.html":"Pay per call, pay per web lead, SEO, PPC and local business optimization. Compare NeedCalls services and find the right mix.",
 "industries.html":"Live calls and web leads for home services, insurance, Medicare, legal, solar, auto transport and more. Explore the industries we serve.",
 "compliance.html":"How NeedCalls handles TCPA consent, one-to-one consent, Do Not Call scrubbing, call recording, state rules, lead sourcing and data security.",
 "terms.html":"Terms and Conditions for the NeedCalls.com website and services.",
 "privacy.html":"How NeedCalls collects, uses, shares and protects personal information, and the privacy choices available to you."}
for x in SERVICES: DESC[x["file"]]=x["lede"]
for d in INDUSTRIES: DESC[d["file"]]=f'{d["name"]} leads and live calls. '+d["lede"]
def cut(t,n=160): return t if len(t)<=n else t[:t.rfind(' ',0,n-1)].rstrip(',.')+'.'
sprite=rd('sprite.html')
def head(title,fn=None):
    seo=''
    if fn:
        url=DOMAIN+('' if fn=='index.html' else fn); d=html.escape(cut(DESC[fn]))
        seo=f'''<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="NeedCalls.com">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{d}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{DOMAIN}assets/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<meta name="theme-color" content="#0B1B44">
'''
        if fn in ('terms.html','privacy.html'): pass
        if fn=='index.html': seo+='<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"NeedCalls.com","url":"https://needcalls.com/","logo":"https://needcalls.com/assets/needcalls-logo.png","email":"Info@needcalls.com","telephone":"+1-866-849-1152"}</script>\n'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
{seo}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css?v={ver}">
</head>
<body>
'''
for fn,vid,act,title,main,js in PAGES:
    out=head(title,fn)+sprite+TOPBAR+'\n'+header(act)+'\n\n<main id="top">\n'+main+'</main>\n\n'+footer()+'\n\n<script>\n{\n'+js+'\n'+COMMON_JS+'\n}\n</script>\n</body>\n</html>\n'
    out=re.sub(r'<svg(?![^>]*(?:aria-hidden|role=))','<svg aria-hidden="true"',out)
    open(f'{SITE}/{fn}','w').write(out)
# ---- single-file preview with hash-routed views ----
L='data:image/png;base64,'+base64.b64encode(open(SITE+'/assets/needcalls-logo.png','rb').read()).decode()
LW='data:image/png;base64,'+base64.b64encode(open(SITE+'/assets/needcalls-logo-white.png','rb').read()).decode()
views=''
for fn,vid,act,title,main,js in PAGES:
    m=main if vid=='home' else main.replace('id="contact"',f'id="contact-{vid}"').replace('id="compare"',f'id="compare-{vid}"' if vid!='all-services' else 'id="compare"')
    views+=f'<div id="{vid}" data-view data-title="{html.escape(title)}"{"" if vid=="home" else " hidden"} data-nav="{act}">\n{m}</div>\n'
scripts=''.join(f'<script>\n{{\n{js}\n}}\n</script>\n' for *_,js in PAGES if js)
router='''<script>
{
const nav=[...document.querySelectorAll('.links>a,.links .dd-t')];
const route=()=>{const h=decodeURIComponent(location.hash.slice(1));const el=h?document.getElementById(h):null;
  const view=(el&&el.closest('[data-view]'))||document.getElementById('home');
  document.querySelectorAll('[data-view]').forEach(v=>v.hidden=v!==view);
  nav.forEach(a=>{const t=a.getAttribute('href').slice(1);const on=t===view.id||(view.dataset.nav==='services'&&t==='all-services')||(view.dataset.nav==='industries'&&t==='all-industries');on?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current')});
  if(!el||el===view||h==='top')scrollTo({top:0,behavior:'instant'});else requestAnimationFrame(()=>el.scrollIntoView());
  document.title=view.dataset.title;};
addEventListener('hashchange',route);route();
}
</script>'''
pv=head("NeedCalls homepage")+sprite+TOPBAR+'\n'+header("")+'\n<main id="top">\n'+views+'</main>\n'+footer()+'\n'+scripts+'<script>\n{\n'+COMMON_JS+'\n}\n</script>\n'+router+'\n</body>\n</html>\n'
pv=re.sub(r'<svg(?![^>]*(?:aria-hidden|role=))','<svg aria-hidden="true"',pv)
pv=re.sub(r'<link rel="stylesheet" href="assets/site\.css[^"]*">',lambda m:'<style>\n'+css+'</style>',pv)
fmap={p[0]:p[1] for p in PAGES}
pv=re.sub(r'href="([a-z-]+\.html)#([^"]+)"',lambda m:f'href="#{m[2]}"',pv)
pv=re.sub(r'href="([a-z-]+\.html)"',lambda m:f'href="#{"top" if m[1]=="index.html" else fmap[m[1]]}"',pv)
pv=pv.replace(' aria-current="page"','').replace(str([d['file'] for d in INDUSTRIES]),str(['#'+d['slug'] for d in INDUSTRIES]))
pv=pv.replace('src="assets/needcalls-logo-white.png"',f'src="{LW}"').replace('src="assets/needcalls-logo.png"',f'src="{L}"')
assert 'assets/' not in pv and not re.search(r'href="[^"#]*\.html',pv)
ids=re.findall(r'\sid="([^"]+)"',pv); dup=sorted({i for i in ids if ids.count(i)>1})
open(SITE+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{DOMAIN}{"" if p[0]=="index.html" else p[0]}</loc></url>\n' for p in PAGES)+'</urlset>\n')
open(SITE+'/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n')
nf=head("Page not found | NeedCalls").replace('href="assets/','href="/assets/')+sprite+TOPBAR+header("").replace('href="','href="/').replace('href="/#','href="#').replace('href="/tel','href="tel').replace('src="assets','src="/assets')+'''<main id="top"><section class="hw-hero"><div class="wrap"><div class="pf-intro"><span class="pill"><b>404</b>Page not found</span><h1>We couldn't find <em>that page.</em></h1><p class="lede">The page may have moved. Head back to the homepage or call us at <a href="tel:+18668491152">+1 (866) 849-1152</a>.</p><div class="cta"><a class="btn primary" href="/">Back to homepage</a><a class="btn line" href="/industries.html">Browse industries</a></div></div></div></section></main><script>{'''+COMMON_JS.replace("document.getElementById('yr').textContent=new Date().getFullYear();","")+'''}</script></body></html>\n'''
open(SITE+'/404.html','w').write(re.sub(r'<svg(?![^>]*(?:aria-hidden|role=))','<svg aria-hidden="true"',nf))
os.makedirs(PREV,exist_ok=True); open(PREV+'/index.html','w').write(pv)
print('pages',len(PAGES),'preview bytes',len(pv),'dup ids',dup)
