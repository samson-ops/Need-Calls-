def I(n,s=16): return f'<svg width="{s}" height="{s}" aria-hidden="true"><use href="#i-{n}"/></svg>'
V={}
V["pay-per-call"]=f'''<div class="vx vx-call">
  <div class="vx-card main"><div class="vx-row"><span class="vx-av">{I("phone",22)}</span><div><b>Incoming call</b><span>Roof repair · Tampa, FL</span></div><span class="tag ok">Live</span></div>
    <div class="wave">{''.join(f'<i style="--h:{h}%"></i>' for h in [30,55,80,45,95,60,35,70,90,50,40,75,60,85,45,30,65,50])}</div>
    <div class="vx-row sm"><span>Transferring to your team</span><b>02:14</b></div></div>
  <div class="vx-chips"><span>{I("check",14)}In service area</span><span>{I("check",14)}Not a duplicate</span><span>{I("check",14)}Passed your questions</span></div>
</div>'''
V["pay-per-web-lead"]=f'''<div class="vx vx-lead">
  <div class="vx-card form"><b class="vx-t">Get a free quote</b>
    <div class="vf"><span>Name</span><div>Jordan Miles</div></div><div class="vf"><span>Phone</span><div>(555) 010-2234</div></div>
    <div class="vf"><span>ZIP code</span><div>33602</div></div><div class="vf"><span>Service needed</span><div>Roof replacement</div></div>
    <div class="vbtn">Submit</div></div>
  <div class="vx-arrow">{I("arrow",18)}</div>
  <div class="vx-card crm"><span class="vx-av g">{I("check",20)}</span><b>New lead in your CRM</b><span>Delivered in real time</span>
    <ul><li><span>Verified phone</span>{I("check",14)}</li><li><span>Verified email</span>{I("check",14)}</li><li><span>Consent</span>{I("check",14)}</li></ul></div>
</div>'''
V["seo"]=f'''<div class="vx vx-seo">
  <div class="vx-card"><div class="sbar">{I("search",16)}<span>roof repair near me</span></div>
    <div class="sr hl"><span class="rk">1</span><div><small>yourbusiness.com</small><b>Roof Repair in Tampa | Same-Day Service</b><p>Licensed local roofers for leaks, storm damage and replacements.</p></div></div>
    <div class="sr"><span class="rk">2</span><div><small>competitor-one.com</small><b class="ph"></b><p class="ph s"></p></div></div>
    <div class="sr"><span class="rk">3</span><div><small>competitor-two.com</small><b class="ph"></b><p class="ph s"></p></div></div></div>
  <div class="vx-card spark"><span>Organic visibility</span><svg viewBox="0 0 200 60" preserveAspectRatio="none" aria-hidden="true"><path d="M0 52 L25 50 L50 46 L75 44 L100 36 L125 30 L150 22 L175 16 L200 8" fill="none" stroke="#12a36b" stroke-width="3" vector-effect="non-scaling-stroke"/></svg></div>
</div>'''
V["ppc"]=f'''<div class="vx vx-ppc">
  <div class="vx-card ad"><small><b>Sponsored</b> · yourbusiness.com</small><b class="ad-h">24/7 Emergency Plumber | Fast Local Service</b><p>Licensed plumbers on call now. Upfront pricing. Serving the whole metro area.</p>
    <div class="adx"><span>{I("phone",14)}Call now</span><span>Get a quote</span><span>Service areas</span></div></div>
  <div class="vx-card metrics"><b>Campaign focus</b>
    <div class="mb"><span>Calls</span><i style="--w:86%"></i></div><div class="mb"><span>Form leads</span><i style="--w:64%"></i></div><div class="mb"><span>Wasted spend</span><i class="lo" style="--w:14%"></i></div></div>
</div>'''
V["local-business-optimization"]=f'''<div class="vx vx-gbp">
  <div class="map"><i class="pin p1"></i><i class="pin p2"></i><i class="pin you">{I("pin",18)}</i><i class="pin p3"></i><span class="road r1"></span><span class="road r2"></span></div>
  <div class="vx-card biz"><b>Your Business</b><div class="stars">{I("star",14)*5}<span>Reviews</span></div><span class="open">Open now · Roofing contractor</span>
    <div class="bact"><span>{I("phone",15)}Call</span><span>{I("pin",15)}Directions</span><span>{I("search",15)}Website</span></div></div>
</div>'''
