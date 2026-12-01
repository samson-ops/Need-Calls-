{
const ico=(id,s=22)=>`<svg width="${s}" height="${s}" aria-hidden="true"><use href="#i-${id}"/></svg>`;
const industries=[
["home","Home services","Homeowners calling about repairs, replacements and installs, routed to contractors by ZIP code and job type.",["Roofing","HVAC","Plumbing","Electrical","Remodeling","Water damage"]],
["truck","Auto transport","Customers who need a vehicle shipped, connected with carriers and brokers while they're comparing quotes.",["Open transport","Enclosed transport","Door-to-door","Cross-country"]],
["heart","Health insurance","Consumers shopping for coverage, connected to licensed agents and agencies with consent captured up front.",["ACA marketplace","Individual and family","Short-term","Supplemental"]],
["pill","Medicare","Seniors comparing plans, routed to licensed agents during enrollment periods and year-round.",["Medicare Advantage","Supplement","Part D","Special enrollment"]],
["car","Auto insurance","Drivers shopping for a better rate or a new policy, ready to talk to an agent or carrier.",["New policies","Switching carriers","Non-standard","Commercial auto"]],
["shield","Life and final expense","Consumers planning for their family's future, connected to agents who can quote and close.",["Term life","Whole life","Final expense","Burial insurance"]],
["scale","Legal","People who need an attorney now, screened on case type and jurisdiction before they reach your intake team.",["Personal injury","Mass tort","Family law","Workers' comp","Criminal defense"]],
["sun","Solar and energy","Homeowners interested in cutting energy costs, qualified on ownership, roof and utility before transfer.",["Residential solar","Battery storage","Energy efficiency"]],
["dollar","Debt and finance","Consumers looking for financial relief or funding, screened on debt level and eligibility.",["Debt relief","Tax relief","Personal loans","Credit repair"]],
["lock","Home security","Homeowners and renters ready to protect their property, connected to dealers and installers.",["Alarm systems","Cameras","Smart home","Monitoring"]],
["building","Real estate and mortgage","Buyers, sellers and homeowners exploring a move or a refinance, routed to agents and lenders.",["Home buyers","Home sellers","Refinance","Reverse mortgage"]],
["tool","Home improvement","Homeowners planning projects, matched to contractors who serve their area and project size.",["Windows and doors","Bath and kitchen","Flooring","Gutters","Siding"]],
["cap","Education","Prospective students exploring programs, connected with schools and admissions teams.",["Degree programs","Trade schools","Online learning"]],
["plane","Travel","Travelers ready to book, connected to agencies and providers while they're planning.",["Vacation packages","Cruises","Timeshare"]],
["brief","Business services","Businesses looking for vendors and solutions, routed to B2B sales teams.",["Merchant services","Business funding","Software","Telecom"]]];
const IND_HREF=__IND_HREF__;
const indList=document.getElementById('ind-list'),indPanel=document.getElementById('ind-panel');
indList.innerHTML=industries.map(([i,n],k)=>`<button class="itab" role="tab" id="itab-${k}" aria-controls="ind-panel" aria-selected="${k===0}" tabindex="${k===0?0:-1}" data-k="${k}">${ico(i,20)}${n}</button>`).join('')+`<a class="itab more" href="#form">${ico('arrow',20)}Don't see yours? Ask us</a>`;
const showInd=k=>{const [i,n,d,x]=industries[k];
  indList.querySelectorAll('[role=tab]').forEach(t=>{const on=+t.dataset.k===k;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1});
  indPanel.setAttribute('aria-labelledby','itab-'+k);
  indPanel.innerHTML=`<div class="ip-anim"><div class="ip-l"><div class="ip-top"><span class="ip-ic">${ico(i,32)}</span><div><small>Vertical</small><h3>${n}</h3></div></div><p>${d}</p>
  <div class="ip-cta"><a class="btn primary" href="#form" data-ind="${n}">Get ${n==='Medicare'?n:n.toLowerCase()} leads ${ico('arrow',18)}</a><span>Pay only for leads that qualify.</span></div><a class="ip-more" href="${IND_HREF[k]}">Explore ${n==='Medicare'?n:n.toLowerCase()} leads ${ico('arrow',16)}</a></div>
  <div class="ip-grid"><div><h4>Common campaigns</h4><div class="ip-chips">${x.map(t=>`<span>${t}</span>`).join('')}</div></div>
  <div><h4>Available as</h4><div class="ip-av"><div><span class="ic">${ico('phone',16)}</span>Phone leads</div><div><span class="ic">${ico('mail',16)}</span>Web leads</div></div></div></div></div>`;};
indList.addEventListener('click',e=>{const t=e.target.closest('[role=tab]');if(t){showInd(+t.dataset.k);t.scrollIntoView({block:'nearest',inline:'nearest'})}});
indList.addEventListener('keydown',e=>{const t=e.target.closest('[role=tab]');if(!t)return;const d={ArrowDown:1,ArrowRight:1,ArrowUp:-1,ArrowLeft:-1}[e.key];if(!d)return;e.preventDefault();const k=(+t.dataset.k+d+industries.length)%industries.length;showInd(k);document.getElementById('itab-'+k).focus()});
indPanel.addEventListener('click',e=>{const a=e.target.closest('[data-ind]');if(a){const s=document.getElementById('f-ind');if(s){s.value=a.dataset.ind;s.closest('.fl').classList.remove('bad')}}});
showInd(0);
const mq=industries.map(([i,n])=>`<li>${ico(i,22)}${n}</li>`).join('');document.getElementById('marq').innerHTML=mq+mq.replace(/<li>/g,'<li aria-hidden="true">');
const whys=[["target","Precise targeting","Filter by ZIP code, state, time of day and your own qualifying questions."],
["filter","Screened before you pay","Duplicate, out-of-area and short calls are filtered so budget goes to real conversations."],
["shield","Compliance first","Traffic sourced with documented consumer consent, run with TCPA and DNC requirements in mind."],
["mic","Full transparency","Recordings, caller ID and source details let you audit every call you're billed for."],
["chart","Real-time reporting","Volume, duration and conversion in one dashboard, with caps you can change any time."],
["handshake","A dedicated manager","One point of contact who tunes your campaign as your capacity and goals change."]];
document.getElementById('whys').innerHTML=whys.map(([i,t,d])=>`<div class="why"><span class="ic">${ico(i,20)}</span><h3>${t}</h3><p>${d}</p></div>`).join('');

const pool=[["Health plan enrollment","Dallas, TX","ok","Connected"],["Roof repair estimate","Tampa, FL","ok","Connected"],["Car shipping quote, FL to NY","Miami, FL","ring","Ringing"],["Medicare plan question","Phoenix, AZ","ok","Connected"],["HVAC service call","Columbus, OH","no","Out of area"],["Enclosed vehicle transport","Los Angeles, CA","ok","Connected"],["Water heater replacement","Denver, CO","ring","Ringing"],["Family health coverage","Charlotte, NC","no","Duplicate"]];
const list=document.getElementById('calls');let n=4,routed=24,qual=19;
const row=(c,isNew)=>`<li class="call${isNew?' new':''}"><span class="ic">${ico('phone',18)}</span><div><div class="t">${c[0]}</div><div class="s">${c[1]} · just now</div></div><span class="tag ${c[2]}">${c[3]}</span></li>`;
list.innerHTML=pool.slice(0,4).map(c=>row(c)).join('');
if(!matchMedia('(prefers-reduced-motion: reduce)').matches)setInterval(()=>{const c=pool[n++%pool.length];list.insertAdjacentHTML('afterbegin',row(c,true));if(list.children.length>4)list.lastElementChild.remove();
  routed++;if(c[2]==='ok')qual++;document.getElementById('k1').textContent=routed;document.getElementById('k2').textContent=qual;},3200);

/* ---------------------------------------------------------------
   LEAD FORM SETTINGS
   1. Paste your Web3Forms access key below (free at web3forms.com,
      created with Info@needcalls.com). Every submission is emailed there.
   2. Optional: paste a CRM or Zapier webhook URL to also send each
      submission there as JSON.
---------------------------------------------------------------- */
const NC_FORM={
  web3formsKey:'PASTE_WEB3FORMS_ACCESS_KEY_HERE',
  webhookUrl:''
};
const form=document.getElementById('form'),err=document.getElementById('err');
document.getElementById('f-ind').insertAdjacentHTML('beforeend',industries.map(([,n])=>`<option>${n}</option>`).join('')+'<option>Other</option>');
try{const pre=sessionStorage.getItem('nc-ind');if(pre){const sel=document.getElementById('f-ind');if([...sel.options].some(o=>o.value===pre))sel.value=pre;sessionStorage.removeItem('nc-ind')}}catch(_){}
document.getElementById('seg-type').innerHTML=['Phone leads','Web leads','Both'].map(o=>`<label class="sg"><input type="radio" name="type" value="${o}"><span>${o}</span></label>`).join('');
const segT=document.getElementById('seg-type');segT.addEventListener('change',()=>{segT.classList.remove('bad');if(err.textContent.includes('looking'))err.textContent=''});
const FALLBACK='Please call +1 (866) 849-1152 or email Info@needcalls.com and we will help right away.';
const success=(name,ind,type)=>{const w=document.createElement('div');w.className='ok-wrap';
  w.innerHTML='<div class="ok-c"><svg width="32" height="32" aria-hidden="true"><use href="#i-check"/></svg></div><h3></h3><p>We received your request. A member of the NeedCalls team will reach out within one business day.</p>';
  w.querySelector('h3').textContent='Thanks, '+name.split(' ')[0]+'!';
  const sum=document.createElement('div');sum.className='ok-sum';[ind,type].forEach(t=>{const x=document.createElement('span');x.textContent=t;sum.appendChild(x)});w.appendChild(sum);
  form.replaceChildren(w);w.setAttribute('tabindex','-1');w.focus();};
form.addEventListener('submit',async e=>{e.preventDefault();
  const req=[...form.querySelectorAll('[required]')];req.forEach(el=>el.closest('.fl').classList.toggle('bad',!el.value.trim()));
  const miss=req.filter(el=>!el.value.trim());
  if(miss.length){err.textContent='Please fill in: '+miss.map(el=>el.nextElementSibling.textContent).join(', ')+'.';miss[0].focus();return}
  const ph=document.getElementById('f-phone');if(ph.value.replace(/\D/g,'').length<10){ph.closest('.fl').classList.add('bad');err.textContent='Please enter a valid phone number.';ph.focus();return}
  const em=document.getElementById('f-email');if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em.value.trim())){em.closest('.fl').classList.add('bad');err.textContent='Please enter a valid email address.';em.focus();return}
  const ty=form.querySelector('input[name="type"]:checked');if(!ty){segT.classList.add('bad');err.textContent='Please choose what you are looking for: phone leads, web leads or both.';segT.querySelector('input').focus();return}
  err.textContent='';
  const name=document.getElementById('f-name').value.trim(),ind=document.getElementById('f-ind').value;
  // spam trap: real visitors never see or tick this box
  if(form.querySelector('[name="botcheck"]').checked){success(name,ind,ty.value);return}
  const q=new URLSearchParams(location.search),note=form.querySelector('.qf-note span');
  const lead={name,phone:ph.value.trim(),email:em.value.trim(),industry:ind,lead_type:ty.value,
    page:location.href,referrer:document.referrer||'Direct',utm_source:q.get('utm_source')||'',utm_medium:q.get('utm_medium')||'',utm_campaign:q.get('utm_campaign')||'',
    submitted_at:new Date().toISOString(),consent:note?note.textContent.trim():''};
  if(!NC_FORM.web3formsKey||NC_FORM.web3formsKey.startsWith('PASTE_')){err.textContent='Our online form is being connected. '+FALLBACK;return}
  const btn=form.querySelector('.go'),label=btn.innerHTML;btn.disabled=true;btn.classList.add('busy');btn.innerHTML='<i class="spin" aria-hidden="true"></i>Sending…';
  try{
    const r=await fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},
      body:JSON.stringify({access_key:NC_FORM.web3formsKey,subject:`New NeedCalls lead: ${name} (${ind}, ${ty.value})`,from_name:'NeedCalls.com website',replyto:lead.email,botcheck:false,...lead})});
    const j=await r.json().catch(()=>({}));if(!r.ok||j.success===false)throw new Error(j.message||'Send failed');
    if(NC_FORM.webhookUrl)fetch(NC_FORM.webhookUrl,{method:'POST',mode:'no-cors',keepalive:true,headers:{'Content-Type':'text/plain'},body:JSON.stringify(lead)}).catch(()=>{});
    success(name,ind,ty.value);
  }catch(_){btn.disabled=false;btn.classList.remove('busy');btn.innerHTML=label;err.textContent='Sorry, your request did not go through. '+FALLBACK;}
});
form.addEventListener('input',e=>{const f=e.target.closest('.fl');if(f)f.classList.remove('bad')});form.addEventListener('change',e=>{const f=e.target.closest('.fl');if(f)f.classList.remove('bad')});

}
