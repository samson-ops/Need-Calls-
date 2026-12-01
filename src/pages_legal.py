# Compliance page, Terms and Conditions, Privacy Policy.
def I(n,s=18): return f'<svg width="{s}" height="{s}" aria-hidden="true"><use href="#i-{n}"/></svg>'
ENTITY='[Legal entity name]'; ADDR='[Business mailing address]'; STATE='[State]'; EFF='[Effective date]'
CONTACT='<a href="mailto:Info@needcalls.com">Info@needcalls.com</a> or <a href="tel:+18668491152">+1 (866) 849-1152</a>'

def doc(prefix,sections):
    toc=''.join(f'<li><a href="#{prefix}-{k}">{t}</a></li>' for k,t,_ in sections)
    body=''.join(f'<section class="doc-s" id="{prefix}-{k}"><h2>{t}</h2>{b}</section>' for k,t,b in sections)
    return f'<div class="doc"><nav class="doc-toc" aria-label="On this page"><b>On this page</b><ol>{toc}</ol></nav><div class="doc-b">{body}</div></div>'

def note(): return f'<div class="tpl-note" role="note">{I("shield",18)}<p><b>Template for attorney review.</b> This page is a starting draft and is not legal advice. Have a qualified attorney review it and fill in the bracketed details before relying on it.</p></div>'

def compliance_main(cta):
    pillars=[("check","Documented consent","Consumers agree to be contacted before a lead or call is delivered, and we keep a record of that consent."),
      ("user","One-to-one consent","Campaigns can use consent language that names a single business, for buyers who require it."),
      ("filter","Do Not Call scrubbing","Phone numbers are checked against Do Not Call and suppression lists before contact."),
      ("mic","Call recording","Calls are recorded with disclosures, so you can review exactly what you paid for."),
      ("lock","Data security","Lead data is encrypted in transit and access is limited to the people who need it."),
      ("target","Clean sourcing","Traffic comes from approved sources and clear ads that tell consumers what they're requesting.")]
    pil=''.join(f'<div class="why"><span class="ic">{I(i,20)}</span><h3>{t}</h3><p>{d}</p></div>' for i,t,d in pillars)
    rec=''.join(f'<li>{I("check")}{x}</li>' for x in ["Date and time of the submission","IP address and device information","Page URL where the consent was given","The exact consent language shown","Traffic source and campaign","Phone number and contact details provided"])
    S=[("consent","TCPA and written consent",f'''<p>The Telephone Consumer Protection Act (TCPA) and the FCC's rules limit how businesses can call and text consumers, especially with automated technology or prerecorded messages. We build our campaigns around these rules.</p>
<ul><li>Web forms show clear consent language next to the submit button, explaining who may contact the consumer and how.</li><li>Consent is never a condition of purchase, and the language says so.</li><li>Each lead includes a consent record you can keep for your files.</li><li>Inbound calls are placed by the consumer, who chooses to call after seeing an ad or listing.</li></ul>'''),
     ("one-to-one","One-to-one consent",'''<p>In 2023 the FCC adopted a rule requiring consent to name a single seller. A federal court vacated that rule in January 2025, so it did not take effect. Many buyers still prefer this standard, and some states and carriers expect clear, specific consent.</p>
<p>Where you require it, your campaign can use one-to-one consent, where the consumer agrees to be contacted by your business by name, and the lead is delivered only to you.</p>'''),
     ("dnc","Do Not Call and suppression",'''<ul><li>Outbound contact lists are checked against the National Do Not Call Registry and applicable state lists.</li><li>We maintain an internal do-not-contact list and honor opt-out requests promptly.</li><li>You can send us your own suppression list so existing customers or opted-out numbers are excluded.</li><li>Consumers can ask to stop being contacted at any time by emailing <a href="mailto:Info@needcalls.com">Info@needcalls.com</a>.</li></ul>'''),
     ("recording","Call recording and disclosures",'''<p>Calls are recorded for quality and billing review, and recordings are available in your customer portal. Some states require every party to agree before a call is recorded, so calls include a recording disclosure. If your team records calls on your side, make sure your own disclosures meet the rules in the states you serve.</p>'''),
     ("states","State rules",'''<p>Several states have their own telemarketing and consent laws, sometimes called mini-TCPA laws. These can limit calling hours, the number of call attempts, and the use of automated dialing, and some require telemarketers to register.</p>
<ul><li>Campaigns can be limited to the states where you are licensed or choose to operate.</li><li>Calling hours are set by the consumer's local time zone.</li><li>Regulated verticals, such as insurance, Medicare, legal and financial services, follow the extra rules that apply to them.</li></ul>'''),
     ("sourcing","Lead sourcing standards",'''<ul><li>Ads and landing pages describe what the consumer is requesting. We don't use misleading offers to generate calls or leads.</li><li>Traffic partners must follow our standards, and sources that don't are removed.</li><li>Calls and leads are screened for duplicates, out-of-area requests and your qualifying questions before delivery.</li><li>Every lead shows its source, so you can see where your customers come from.</li></ul>'''),
     ("security","Data security and privacy",'''<ul><li>Data is encrypted in transit, and the customer portal requires a secure login.</li><li>Access to lead data is limited to staff who need it to run your campaign.</li><li>Leads are delivered only to the buyers matched to that consumer's request.</li><li>Consumers can learn how their information is used in our <a href="privacy.html">Privacy Policy</a>.</li></ul>'''),
     ("buyers","Your responsibilities as a buyer",'''<p>Compliance is shared. As a buyer, you agree to:</p><ul><li>Contact consumers only about the products or services they requested.</li><li>Hold any licenses required in the states you serve.</li><li>Honor opt-out requests and keep your own Do Not Call list.</li><li>Follow the TCPA, the Telemarketing Sales Rule, CAN-SPAM and state laws when you follow up.</li></ul><p>See our <a href="terms.html">Terms and Conditions</a> for details.</p>'''),
     ("contact","Questions and requests",f'<p>To ask about our compliance practices, request consent records for a lead, or report a concern, contact {CONTACT}. Consumers who want to stop being contacted can use the same contact details.</p><p class="small">This page describes our practices and is not legal advice. Talk to your own attorney about the rules that apply to your business.</p>')]
    return f'''<section class="hw-hero">
  <div class="wrap"><div class="pf-intro">
    <span class="pill"><b>Compliance</b>Consent, quality and data</span>
    <h1>Compliance built into <em>every call and lead.</em></h1>
    <p class="lede">Calls and leads are only valuable when they're real and the consent is clean. Here's how we source, screen, record and protect every one we deliver.</p>
    <div class="cta"><a class="btn primary" href="index.html#form">Talk to our team {I("arrow")}</a><a class="btn line" href="#cp-consent">Read our standards</a></div>
  </div></div>
</section>
<section class="band">
  <div class="wrap">
    <div class="head c"><span class="eyebrow">Our standards</span><h2>Six commitments behind every lead</h2></div>
    <div class="grid6">{pil}</div>
  </div>
</section>
<section class="band mist">
  <div class="wrap sv-two">
    <div><span class="eyebrow">Consent records</span><h2>Proof of consent, lead by lead</h2><p class="lede">Every web lead comes with a record of how and when the consumer agreed to be contacted, so you can answer questions with confidence.</p></div>
    <div class="sv-get"><h3>Each consent record includes</h3><ul>{rec}</ul></div>
  </div>
</section>
<section class="band">
  <div class="wrap">{doc("cp",S)}</div>
</section>
{cta}'''

def terms_main():
    S=[("accept","Agreement to these terms",f'<p>These Terms and Conditions ("Terms") apply to your use of the NeedCalls.com website and to the services provided by {ENTITY} ("NeedCalls," "we," "us"). By using the website or our services, you agree to these Terms. If you are using our services for a business, you agree on behalf of that business.</p>'),
     ("services","Our services",'<p>We provide pay-per-call, pay-per-web-lead, search engine optimization, pay-per-click management and local business optimization services. The specific services, pricing, targeting, volume and delivery terms for each customer are set out in a separate insertion order, proposal or service agreement ("Order"). If an Order conflicts with these Terms, the Order controls.</p>'),
     ("accounts","Accounts and customer portal",'<p>Customers receive login credentials for our customer portal. You are responsible for keeping your credentials secure and for all activity under your account. Tell us right away if you believe your account has been accessed without permission.</p>'),
     ("leads","Calls and leads",'<ul><li>Calls and leads are delivered based on the criteria, territory, hours and caps in your Order.</li><li>What counts as a billable call or lead, and any return or credit process, is defined in your Order.</li><li>We do not guarantee any particular volume, conversion rate or sales result.</li></ul>'),
     ("buyer","Your compliance obligations",'<p>You agree to use calls and leads only to contact consumers about the products or services they requested, and to comply with all applicable laws, including the Telephone Consumer Protection Act, the Telemarketing Sales Rule, the CAN-SPAM Act, Do Not Call rules, state telemarketing laws, privacy laws and any licensing requirements for your industry. You will honor opt-out requests and will not resell or share leads unless your Order allows it. See our <a href="compliance.html">Compliance</a> page.</p>'),
     ("payment","Fees and payment",'<p>You agree to pay the fees in your Order. Unless your Order says otherwise, invoices are due on receipt, and we may pause delivery on past-due accounts. Fees do not include taxes, which you are responsible for.</p>'),
     ("marketing","Marketing services",'<p>For SEO, PPC and local optimization services, rankings, ad performance and platform policies are controlled by third parties such as Google and Microsoft. We will use reasonable efforts to achieve your goals but cannot guarantee rankings, placements or results. Ad spend paid to advertising platforms is handled as described in your Order.</p>'),
     ("use","Acceptable use",'<p>You may not use our website or services to break the law, send unsolicited messages, interfere with our systems, scrape or copy our content, or misrepresent your identity or business.</p>'),
     ("ip","Intellectual property",'<p>The website, platform, software, content and trademarks are owned by NeedCalls or its licensors. You may use them only as needed to receive the services. Lead data delivered to you may be used under the terms of your Order.</p>'),
     ("confidential","Confidentiality",'<p>Each party will protect the other\'s non-public business information, including pricing and campaign details, and use it only to perform under these Terms and the Order.</p>'),
     ("disclaimer","Disclaimers",'<p>The website and services are provided "as is" and "as available." To the extent the law allows, we disclaim all implied warranties, including merchantability, fitness for a particular purpose and non-infringement.</p>'),
     ("liability","Limitation of liability",'<p>To the extent the law allows, NeedCalls will not be liable for indirect, incidental, special, consequential or punitive damages, or for lost profits or revenue. Our total liability for any claim is limited to the fees you paid us in the [three] months before the claim arose.</p>'),
     ("indemnity","Indemnification",'<p>You agree to defend and indemnify NeedCalls against claims arising from your use of calls or leads, your contact with consumers, your violation of law, or your breach of these Terms.</p>'),
     ("term","Termination",'<p>Either party may end services as described in the Order. We may suspend or end access if you breach these Terms or misuse leads. Sections that by their nature should survive, such as payment, confidentiality, liability and indemnification, will survive.</p>'),
     ("law","Governing law",f'<p>These Terms are governed by the laws of the State of {STATE}, without regard to conflict of law rules. Disputes will be resolved in the state or federal courts located in [County], {STATE}.</p>'),
     ("changes","Changes to these terms",'<p>We may update these Terms from time to time. The updated version will be posted on this page with a new effective date. Continued use of the website or services means you accept the updated Terms.</p>'),
     ("contact","Contact us",f'<p>{ENTITY}<br>{ADDR}<br>{CONTACT}</p>')]
    return legal_page("Terms and Conditions","The terms that apply to the NeedCalls website and services.","tc",S)

def privacy_main():
    S=[("intro","Overview",f'<p>This Privacy Policy explains how {ENTITY} ("NeedCalls," "we," "us") collects, uses and shares personal information through NeedCalls.com, our lead forms, our phone lines and our customer portal.</p>'),
     ("collect","Information we collect",'<ul><li><b>Information you give us:</b> name, phone number, email address, ZIP code and details you provide in a form or on a call, such as the service you need.</li><li><b>Business customer information:</b> company name, contact details, billing details and campaign settings.</li><li><b>Call information:</b> caller ID, call time, duration and call recordings.</li><li><b>Automatic information:</b> IP address, browser and device type, pages viewed, referring URL and cookie data.</li><li><b>Consent records:</b> the time, page and consent language shown when you submitted a form.</li></ul>'),
     ("use","How we use information",'<ul><li>To connect you with businesses that can help with the product or service you requested.</li><li>To respond to inquiries and provide our services to business customers.</li><li>To verify, screen and prevent duplicate or fraudulent submissions.</li><li>To keep consent records and meet legal obligations.</li><li>To operate, secure and improve our website, and to measure our advertising.</li></ul>'),
     ("share","How we share information",'<ul><li><b>With matched businesses:</b> if you request a quote or service, we share your information with the business or businesses you agreed to be contacted by. Their use of your information is governed by their own privacy policies.</li><li><b>With service providers:</b> companies that help us host the website, place calls, verify data, send email and run advertising.</li><li><b>For legal reasons:</b> to comply with law, respond to legal requests or protect rights and safety.</li><li><b>In a business transfer:</b> as part of a merger, acquisition or sale of assets.</li></ul><p>Sharing your information with matched businesses may be considered a "sale" or "sharing" under some state privacy laws. See your choices below.</p>'),
     ("contact-pref","Calls, texts and emails",'<p>If you agree to be contacted, businesses may call or text you, including with automated technology, at the number you provide. Consent is not a condition of purchase. Message and data rates may apply. You can opt out of texts by replying STOP, ask a caller to stop calling, unsubscribe from emails using the link in the email, or contact us to stop all contact.</p>'),
     ("cookies","Cookies and analytics",'<p>We use cookies and similar technologies to run the website, remember preferences, understand traffic and measure advertising. You can control cookies in your browser settings. Some browsers send a Global Privacy Control signal, which we treat as a request to opt out of sale or sharing where the law requires.</p>'),
     ("rights","Your privacy rights",'<p>Depending on where you live, including California, Colorado, Connecticut, Virginia, Texas and other states with privacy laws, you may have the right to:</p><ul><li>Know what personal information we collect and how it is used and shared</li><li>Access, correct or delete your personal information</li><li>Opt out of the sale or sharing of personal information and of targeted advertising</li><li>Not be discriminated against for using these rights</li></ul><p>To make a request, contact us using the details below. We will verify your request before acting on it, and you may use an authorized agent.</p>'),
     ("retention","Data retention",'<p>We keep personal information only as long as needed for the purposes in this policy, including to keep consent records and meet legal, accounting and dispute-resolution needs.</p>'),
     ("security","Security",'<p>We use reasonable administrative, technical and physical safeguards to protect personal information, including encryption in transit and limited access. No system is completely secure.</p>'),
     ("children","Children",'<p>Our website and services are not directed to children under 16, and we do not knowingly collect their personal information.</p>'),
     ("changes","Changes to this policy",'<p>We may update this Privacy Policy from time to time. The updated version will be posted on this page with a new effective date.</p>'),
     ("contact","Contact us",f'<p>{ENTITY}<br>{ADDR}<br>{CONTACT}</p>')]
    return legal_page("Privacy Policy","How NeedCalls collects, uses and protects personal information.","pp",S)

def legal_page(title,sub,prefix,S):
    return f'''<section class="hw-hero lg-hero">
  <div class="wrap"><div class="pf-intro">
    <span class="pill"><b>Legal</b>Effective {EFF}</span>
    <h1>{title}</h1>
    <p class="lede">{sub}</p>
  </div></div>
</section>
<section class="band">
  <div class="wrap">{note()}{doc(prefix,S)}</div>
</section>
'''
