{
const ico=(id,s=20)=>`<svg width="${s}" height="${s}" aria-hidden="true"><use href="#i-${id}"/></svg>`;
const rows=[["Jordan M.","Phone","Tampa, FL","Qualified","ok"],["Priya S.","Web","Austin, TX","New","ring"],["Luis R.","Phone","Phoenix, AZ","Qualified","ok"],["Dana K.","Web","Denver, CO","Contacted","ring"],["Chris T.","Phone","Atlanta, GA","Qualified","ok"]];
const fb=document.getElementById('dfeed');
const tr=r=>`<tr><td><b>${r[0]}</b></td><td><span class="ty ${r[1]==='Phone'?'p':'w'}">${ico(r[1]==='Phone'?'phone':'mail',12)}${r[1]}</span></td><td>${r[2]}</td><td><span class="tag ${r[4]}">${r[3]}</span></td><td class="sync">${ico('check',14)}Synced</td></tr>`;
fb.innerHTML=rows.slice(0,4).map(tr).join('');let n=4;
if(!matchMedia('(prefers-reduced-motion: reduce)').matches)setInterval(()=>{fb.insertAdjacentHTML('afterbegin',tr(rows[n++%rows.length]).replace('<tr>','<tr class="new">'));fb.lastElementChild.remove()},3500);
const g=[["phone","Live call transfers","Phone leads ring straight through to your team, with caller details on screen."],["mic","Call recordings","Listen back to any phone lead to coach your team and verify quality."],["plug","CRM delivery","Every lead pushed to your CRM in real time by API or webhook."],["chart","Real-time reporting","Volume, connect rates and call length by campaign, hour and day."],["target","Campaign controls","Change areas, hours and daily caps, or pause a campaign any time."],["shield","Secure access","Private logins for your team, with each lead visible only to you."]];
document.getElementById('pfg').innerHTML=g.map(([i,t,d])=>`<div class="why"><span class="ic">${ico(i)}</span><h3>${t}</h3><p>${d}</p></div>`).join('');
}
