{
const ico=(id,s=20)=>`<svg width="${s}" height="${s}" aria-hidden="true"><use href="#i-${id}"/></svg>`;
const steps=[
["phone","Kickoff call","We learn your business and agree on the details of your campaign.",["Your vertical and services","Service areas and business hours","Daily and monthly caps","What counts as a qualified lead","Your price per lead"],"Tell us what a great customer looks like."],
["target","Campaign build","Our team builds and funds the marketing that will generate your leads.",["Ads on search, social and partner sites","Landing pages and call tracking numbers","Screening questions and routing rules","Delivery set up to your phones and CRM"],"Nothing. We handle the build."],
["filter","Launch and screening","Your campaign goes live and every call and form fill is checked before it reaches you.",["Service area and hours check","Duplicate and repeat-caller filtering","Consent captured and recorded","Your qualifying questions applied"],"Make sure your team is ready to answer."],
["plug","Real-time delivery","Qualified leads go straight to you the moment they happen.",["Live calls transferred to your team","Web leads sent to your CRM, email or text","Every lead visible in your platform login","Recordings available on phone leads"],"Answer the phone and follow up fast."],
["chart","Billing and optimization","You're billed per lead delivered, and we keep tuning the campaign.",["Simple per-lead billing","Reporting on every lead and call","Volume adjusted up or down on request","Invalid leads reviewed and credited"],"Tell us when you want more, or less."]];
document.getElementById('proc').innerHTML=steps.map(([i,t,d,l,y],k)=>`<li class="ps"><div class="ps-n"><span>${k+1}</span></div><div class="ps-c"><div class="ps-t"><span class="ic">${ico(i,22)}</span><div><small>Step ${k+1}</small><h3>${t}</h3></div></div><p>${d}</p><div class="ps-g"><div><h4>What happens</h4><ul>${l.map(x=>`<li>${ico('check',16)}${x}</li>`).join('')}</ul></div><div class="ps-y"><h4>Your part</h4><p>${y}</p></div></div></div></li>`).join('');
const faq=[["Who pays for the advertising?","We do. NeedCalls funds and manages all of the marketing and ad spend. You only pay for the leads we deliver."],
["What's the difference between a live call lead and a web lead?","A live call lead is a consumer on the phone, transferred to your team in real time. A web lead is a consumer who filled in a form, delivered to your CRM, inbox or phone the moment they submit it."],
["What counts as a billable call?","We agree on the rules up front, such as a minimum call duration and your qualifying questions. Calls that don't meet them, including duplicates and out-of-area callers, aren't billed."],
["Can I choose where and when I get leads?","Yes. You set the service areas, business hours and daily caps, and you can change them or pause at any time."],
["What happens if I get a bad lead?","Leads that don't meet the agreed criteria can be flagged in your platform login and reviewed for credit."],
["Are the leads exclusive?","Talk to us about your vertical. We'll explain exactly how leads are sold and delivered for your campaign before you start."],
["How do I see my leads?","Every customer gets their own login to the NeedCalls platform, with every lead, call and recording, plus delivery to your CRM."]];
document.getElementById('faq').innerHTML=faq.map(([q,a],k)=>`<details${k===0?' open':''}><summary>${q}<span aria-hidden="true">${ico('chev',18)}</span></summary><p>${a}</p></details>`).join('');
}
