import os, html, shutil
OUT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPD='25 Nov 2026'
# Affiliate destinations: swap to tracked links when Adam's programs are approved.
GO={
 'bambulab':('Bambu Lab','https://bambulab.com/'),
 'creality':('Creality','https://www.creality.com/'),
 'elegoo':('Elegoo','https://www.elegoo.com/'),
 'anycubic':('Anycubic','https://store.anycubic.com/'),
 'prusa':('Prusa Research','https://www.prusa3d.com/'),
 'sovol':('Sovol','https://sovol3d.com/'),
}
AMZ_TAG='cheapadeal-20'
def amz(q,label='Check price on Amazon'):
    from urllib.parse import quote_plus
    return f'<a class="btn amz" href="https://www.amazon.com/s?k={quote_plus(q)}&tag={AMZ_TAG}" rel="sponsored nofollow noopener">{label}</a>'
def go(k,label=None): return f'<a class="btn" href="/go/{k}/" rel="sponsored nofollow">{label or "Check price at "+GO[k][0]}</a>'
NAV=[('/best-3d-printers-for-beginners/','Printers'),('/free-3d-model-sites/','Free models'),('/pla-vs-petg/','Filament'),('/3d-printing-events-2027/','Events')]
GUIDE={'/best-3d-printers-for-beginners/':'g1','/free-3d-model-sites/':'g2','/pla-vs-petg/':'g3','/resin-vs-fdm/':'g4','/3d-printing-events-2027/':'g5'}
MARK='<svg class="mark" viewBox="0 0 28 22" aria-hidden="true"><rect x="6" y="0" width="16" height="5" rx="2.5" fill="#FFC21A"/><rect x="3" y="8" width="22" height="5" rx="2.5" fill="currentColor"/><rect x="0" y="16" width="28" height="5" rx="2.5" fill="currentColor"/></svg>'
def shell(path,title,desc,body,robots='index,follow',schema=''):
    nav=''.join(f'<a href="{u}"{" aria-current=page" if u==path else ""}>{t}</a>' for u,t in NAV)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><meta name="robots" content="{robots}">
<link rel="canonical" href="https://3dliveevent.com{path}"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="/style.css">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="https://3dliveevent.com{path}"><meta property="og:type" content="website">{schema}
</head><body class="{GUIDE.get(path,'g0')}">
<header class="bar"><div class="wrap"><a class="logo" href="/">{MARK}3D Live Event</a><nav>{nav}</nav></div></header>
<main>{body}</main>
<footer class="foot"><div class="wrap"><div><strong>3D Live Event</strong><p>Plain-English guides to desktop 3D printing: what to buy, where to find models, which filament to use, and which shows are worth the trip.</p></div><div><p>Some links are affiliate links. If you buy through them we may earn a commission at no extra cost to you. As an Amazon Associate we earn from qualifying purchases. It does not change what we recommend. Specs and prices change often, so check the maker's page before you buy.</p><p class="flinks"><a href="/about/">About</a> <a href="/privacy/">Privacy</a></p></div></div></footer>
</body></html>'''
def art(path,title,h1,desc,lead,body,crumb):
    return shell(path,title,desc,f'''<div class="wrap doc"><p class="crumb"><a href="/">Home</a> / {crumb}</p><p class="kicker">Updated {UPD}</p><h1 class="layered">{h1}</h1><div class="wall" aria-hidden="true"></div><p class="lead">{lead}</p>{body}</div>''')
pages={}

# ---------- PRINTERS ----------
P=[
('bambulab','Bambu Lab A1 Mini','Best first printer for most people','Small, quiet, open-frame printer with full auto-calibration. Build area is 180 mm on each side, which covers figures, tools, organisers and most household prints. It handles PLA and PETG well. An optional AMS lite unit adds up to four colours.',['Very easy setup, calibrates itself','Large slicer and model ecosystem (Bambu Studio, MakerWorld)','Cheapest way into the Bambu ecosystem'],['Small build area','Open frame, so not for ABS/ASA','Closed ecosystem compared with Prusa']),
('bambulab','Bambu Lab A1','Best if you want a bigger bed','Same easy experience as the A1 Mini with a 256 mm build area, so helmets, large props and bigger organisers fit in one piece. Also pairs with the AMS lite for multicolour.',['Bigger prints without stepping up to an enclosed machine','Same auto-calibration as the Mini'],['Open frame','Takes more desk space']),
('bambulab','Bambu Lab P1S / P2S','Best enclosed printer for PETG, ABS and ASA','Enclosed, fast CoreXY printers with a 256 mm build area. The enclosure keeps heat in, which is what you need for ABS and ASA parts that live outdoors or near heat. The P2S is the newer model; the P1S is often discounted.',['Enclosure opens up engineering filaments','Fast and consistent'],['Costs more than the A1 series','Louder than the A1 Mini']),
('creality','Creality Ender-3 V3 SE','Best low-budget printer','The classic budget route. 220 x 220 x 250 mm build volume and auto bed levelling. Expect a little more tinkering than a Bambu, which some people enjoy and some do not.',['Usually the cheapest credible option','Huge community and spare parts'],['More tuning and maintenance','Slower and louder than CoreXY machines']),
('elegoo','Elegoo Centauri Carbon','Best budget enclosed printer','An enclosed CoreXY printer at a price that undercuts most enclosed rivals. Good choice if you want PETG and ABS capability without paying flagship prices.',['Enclosed at a budget price','Fast'],['Software and Wi-Fi are less polished than Bambu']),
('anycubic','Anycubic Kobra S1 Combo','Best budget multicolour setup','Enclosed CoreXY printer bundled with Anycubic\'s multi-material unit, so multicolour printing comes in the box rather than as an add-on.',['Multicolour included in the bundle','Enclosed'],['Multicolour printing wastes filament on every colour change (true for all brands)']),
('prusa','Prusa Core One','Best for long-term reliability and repairability','Prusa\'s enclosed CoreXY printer, available as a kit or assembled. Open-source firmware and slicer, excellent support and parts availability. You pay more up front for a machine you can maintain for years.',['Open ecosystem, repairable, great support','Kit option if you want to learn the machine'],['Higher price','Ships from Europe, check delivery times']),
]
rows=''.join(f'<tr><td><strong>{n}</strong></td><td>{w}</td><td>{amz(n.replace(" / "," "),"Amazon")}</td></tr>' for k,n,w,*_ in P)
cards=''.join(f'''<section class="pick" id="{n.lower().replace(" ","-").replace("/","").replace("--","-")}"><p class="tag">{w}</p><h2>{n}</h2><p>{d}</p><div class="pc"><div><h3>Good</h3><ul class="pros">{"".join(f"<li>{x}</li>" for x in pros)}</ul></div><div><h3>Watch out</h3><ul class="cons">{"".join(f"<li>{x}</li>" for x in cons)}</ul></div></div><p class="buy">{amz(n.replace(' / ',' '))} {go(k,'Buy from '+GO[k][0])}</p></section>''' for k,n,w,d,pros,cons in P)
pages['/best-3d-printers-for-beginners/']=art('/best-3d-printers-for-beginners/','Best 3D Printers for Beginners (2026): 7 Picks by Need','Best 3D printers for beginners in 2026','Seven beginner-friendly 3D printers picked by what you actually want to print: the easiest first printer, budget, enclosed, multicolour and long-term picks.',
'Most beginner regret comes from buying for the wrong job. Pick by what you want to print, not by the spec sheet. Here are seven printers that are easy to live with, grouped by what each one is best at.',
f'''<div class="summary"><h2>Quick picks</h2><table><thead><tr><th>Printer</th><th>Best for</th><th></th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>How to choose in 30 seconds</h2><ul class="steps"><li><strong>Just starting, printing PLA at home?</strong> Get an A1 Mini, or the A1 if you want bigger prints.</li><li><strong>Want parts that survive heat and sun (ABS/ASA)?</strong> You need an enclosure: P1S/P2S, Centauri Carbon or Core One.</li><li><strong>Want colour?</strong> Kobra S1 Combo, or any Bambu with an AMS unit.</li><li><strong>Tight budget and happy to tinker?</strong> Ender-3 V3 SE.</li></ul>
{cards}
<h2>What actually matters for a first printer</h2><p><strong>Auto-calibration.</strong> Bed levelling used to be the number one reason beginners gave up. Every printer on this list levels itself.</p><p><strong>Software.</strong> A good slicer with sensible default profiles matters more than top speed. Bambu Studio, PrusaSlicer and Creality Print all ship ready-made profiles.</p><p><strong>Community.</strong> When something goes wrong, a popular printer means someone has already posted the fix.</p><p><strong>Enclosure only if you need it.</strong> For PLA and PETG an open frame is fine and easier to access. Buy an enclosure for ABS/ASA, or if you have pets and kids around.</p>
<h2>FAQ</h2><h3>What is the easiest 3D printer for a complete beginner?</h3><p>The Bambu Lab A1 Mini is the most common answer: it calibrates itself, ships with good profiles and is small enough for a desk.</p><h3>Do I need an enclosed 3D printer?</h3><p>Only for heat-sensitive materials like ABS and ASA, or to keep curious hands away. For PLA, an open printer is fine.</p><h3>Resin or filament for a first printer?</h3><p>Filament (FDM) for most people. Resin gives finer detail for miniatures but needs ventilation, gloves and post-processing. See <a href="/resin-vs-fdm/">resin vs FDM</a>.</p>
<p class="next">Next: <a href="/free-3d-model-sites/">where to find free models</a> · <a href="/pla-vs-petg/">which filament to start with</a></p>''','Printers')

# ---------- FREE MODELS ----------
S=[('Printables','https://www.printables.com/','Prusa\'s model site. High-quality community uploads, good search, active contests and a points system you can trade for filament.'),
('MakerWorld','https://makerworld.com/','Bambu Lab\'s model site. Many models come with ready-made print profiles, so you can print with one click on a Bambu printer.'),
('Thingiverse','https://www.thingiverse.com/','The oldest and largest library. Quality varies, but if a model exists anywhere, it is probably here.'),
('Thangs','https://thangs.com/','Search engine that also indexes models from other sites. Strong geometric search: upload a shape and find similar models.'),
('Cults','https://cults3d.com/','Mix of free and paid models, strong on designer figures, cosplay props and decor.'),
('MyMiniFactory','https://www.myminifactory.com/','Curated, tested-to-print models, strong on tabletop miniatures and sculptures, with free and paid sections.')]
rows=''.join(f'<tr><td><a href="{u}" rel="noopener">{n}</a></td><td>{d}</td></tr>' for n,u,d in S)
pages['/free-3d-model-sites/']=art('/free-3d-model-sites/','6 Best Sites for Free 3D Printing Models (STL Files) in 2026','Best sites for free 3D printing models','The best places to download free STL and 3MF files: Printables, MakerWorld, Thingiverse, Thangs, Cults and MyMiniFactory, and what each is best for.',
'You do not need to design anything to get value from a 3D printer. These six sites cover almost every free model worth printing.',
f'''<table><thead><tr><th>Site</th><th>Best for</th></tr></thead><tbody>{rows}</tbody></table>
<h2>Tips before you hit print</h2><ul><li><strong>Check the "makes".</strong> Photos from people who printed the model tell you more than the designer's render.</li><li><strong>Prefer 3MF with profiles.</strong> A 3MF file can carry the designer's tested settings; an STL is just the shape.</li><li><strong>Read the licence.</strong> Many free models are for personal use only. Selling prints needs a commercial licence.</li><li><strong>Scale carefully.</strong> Scaling a model with tight-fitting parts (hinges, threads) usually breaks the fit.</li></ul>
<h2>FAQ</h2><h3>Are files from these sites safe?</h3><p>Model files (STL, 3MF, OBJ) are shapes, not programs. Download from the sites themselves rather than re-uploads, and avoid executable files.</p><h3>Can I sell what I print?</h3><p>Only if the licence allows it. Look for "commercial use" in the licence, or buy a commercial licence from the designer.</p>
<p class="next">Next: <a href="/best-3d-printers-for-beginners/">pick a printer</a> · <a href="/pla-vs-petg/">pick a filament</a></p>''','Free models')

# ---------- FILAMENT ----------
F=[('PLA','Easiest to print, low warping, wide colour range.','Softens in heat (a hot car will warp it).','Figures, decor, prototypes, most household prints.'),
('PETG','Tougher and more heat-resistant than PLA, food-container friendly grades exist.','Strings more, sticks hard to smooth beds.','Functional parts, brackets, outdoor-ish use, containers.'),
('TPU','Flexible and rubbery.','Slow to print, tricky on some extruders.','Phone cases, gaskets, bumpers, wheels.'),
('ABS / ASA','Strong, heat-resistant; ASA also resists UV.','Fumes and warping, needs an enclosure.','Car parts, outdoor fittings, anything near heat.')]
rows=''.join(f'<tr><td><strong>{a}</strong></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a,b,c,d in F)
pages['/pla-vs-petg/']=art('/pla-vs-petg/','PLA vs PETG (and TPU, ABS, ASA): Which Filament Should You Use?','PLA vs PETG: which filament should you use?','PLA vs PETG compared, plus when to use TPU, ABS and ASA. A simple guide to choosing 3D printer filament.',
'Start with PLA. Move to PETG when a part needs to be tougher or survive some heat. Reach for TPU, ABS or ASA only for specific jobs.',
f'''<table><thead><tr><th>Filament</th><th>Strengths</th><th>Weak spots</th><th>Use it for</th></tr></thead><tbody>{rows}</tbody></table>
<h2>PLA vs PETG in one paragraph</h2><p>PLA is the easy default: it prints cleanly on almost any machine and looks great. Its weakness is heat; it starts to soften around the temperature of a car interior in summer. PETG is tougher, bends before it snaps and handles more heat, but it strings more and needs slightly more tuning. If a print is decorative, use PLA. If it has to do a job, try PETG.</p>
<h2>Buying filament without regret</h2><ul><li><strong>Diameter:</strong> almost every modern printer uses 1.75 mm.</li><li><strong>Keep it dry.</strong> PETG and TPU absorb moisture, which causes stringing and weak prints. Store spools sealed with desiccant.</li><li><strong>Match the brand's profile.</strong> Printer makers ship tuned profiles for their own filament, which is the easiest place to start.</li><li><strong>Buy one colour in bulk</strong> once you know you like a material, rather than many single spools.</li></ul>
<p>{amz("PLA filament 1.75mm","PLA on Amazon")} {amz("PETG filament 1.75mm","PETG on Amazon")} {amz("TPU filament 1.75mm","TPU on Amazon")} {amz("filament dryer box","Filament dryers on Amazon")}</p>
<h2>FAQ</h2><h3>Is PETG stronger than PLA?</h3><p>PETG is tougher (less brittle) and more heat-resistant. PLA can be stiffer, but it snaps rather than bends.</p><h3>Do I need an enclosure for PETG?</h3><p>No. PETG prints fine on open printers. ABS and ASA are the ones that need an enclosure.</p>
<p class="next">Next: <a href="/resin-vs-fdm/">resin vs FDM</a> · <a href="/best-3d-printers-for-beginners/">best beginner printers</a></p>''','Filament')

# ---------- RESIN VS FDM ----------
pages['/resin-vs-fdm/']=art('/resin-vs-fdm/','Resin vs FDM 3D Printing: Which Should You Buy?','Resin vs FDM: which kind of 3D printer?','Resin (SLA/MSLA) vs FDM filament printers compared on detail, cost, mess, safety and what each is best for.',
'FDM printers melt plastic filament and build parts layer by layer. Resin printers cure liquid resin with light. Resin wins on fine detail; FDM wins on almost everything else.',
'''<table><thead><tr><th></th><th>FDM (filament)</th><th>Resin</th></tr></thead><tbody>
<tr><td>Detail</td><td>Good; visible layer lines</td><td>Excellent; near-invisible layers</td></tr>
<tr><td>Part size</td><td>Larger build areas, cheap to scale</td><td>Usually smaller</td></tr>
<tr><td>Strength</td><td>Good, many material options</td><td>Often more brittle (tough resins exist)</td></tr>
<tr><td>Mess and safety</td><td>Low; just plastic</td><td>Gloves, ventilation, washing and UV curing needed</td></tr>
<tr><td>Best for</td><td>Functional parts, props, household items</td><td>Miniatures, jewellery masters, dental, tiny detail</td></tr></tbody></table>
<h2>Who should buy resin</h2><p>Tabletop and miniature painters, and anyone whose prints are smaller than a fist and need fine detail. Plan for a well-ventilated space, nitrile gloves, isopropyl alcohol or a wash station, and a curing light.</p>
<h2>Who should buy FDM</h2><p>Everyone else, especially as a first printer. It is cleaner, cheaper per part, and the models people print most (organisers, tools, props, replacement parts) suit it better.</p>
<p>'''+amz('resin 3D printer','Resin printers on Amazon')+' '+amz('resin 3D printer wash and cure station','Wash and cure stations on Amazon')+'''</p><p class="next">Next: <a href="/best-3d-printers-for-beginners/">best beginner FDM printers</a></p>''','Resin vs FDM')

# ---------- EVENTS ----------
E=[('Apr 2027 (mid-April)','RAPID + TCT','Detroit, USA','North America\'s biggest additive manufacturing show. Industrial focus, big hardware launches.','https://www.rapid3devent.com/'),
('25-27 May 2027','Rapid.Tech 3D','Erfurt, Germany','German user conference and exhibition on additive manufacturing applications.','https://www.rapidtech-3d.de/'),
('27-29 May 2027','TCT Asia','Shanghai, China','Asia\'s largest 3D printing show; where many desktop brands preview new machines.','https://en.tctasia.cn/'),
('15-16 Sep 2027','3D Print Congress & Exhibition','Lyon, France','French industry congress and expo for additive manufacturing.','https://www.3dprint-exhibition.com/'),
('30 Sep - 2 Oct 2027','EXPO3D Istanbul','Istanbul, Turkey','Regional 3D printing and scanning expo.','https://expo3d.istanbul/en/'),
('26-29 Oct 2027','Formnext','Frankfurt, Germany','The world\'s largest additive manufacturing trade fair. If you go to one industry show, make it this one.','https://formnext.mesago.com/')]
MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
def strip(d):
    on=[m for m in MON if m in d]
    return '<span class="yr" aria-hidden="true">'+''.join(f'<i{" class=on" if m in on else ""}></i>' for m in MON)+'</span>'
rows=''.join(f'<div class="ev"><div class="evd">{d}{strip(d)}</div><div><h3>{n}</h3><p class="where">{w}</p><p>{t}</p><p><a href="{u}" rel="noopener">Official site</a></p></div></div>' for d,n,w,t,u in E)
pages['/3d-printing-events-2027/']=art('/3d-printing-events-2027/','3D Printing Events 2027: Trade Shows and Expos Calendar','3D printing events in 2027','Calendar of the main 3D printing and additive manufacturing trade shows in 2027: Formnext, RAPID + TCT, TCT Asia, Rapid.Tech 3D and more.',
'The shows where new printers launch and the industry meets. Dates come from organiser and event-listing pages; always confirm on the official site before booking travel.',
rows+'''<h2>Going for the first time?</h2><ul><li><strong>Register early.</strong> Most shows offer free or discounted visitor passes before a cut-off date.</li><li><strong>Plan by hall.</strong> Big shows group desktop and consumer brands together; start there if you are not an industrial buyer.</li><li><strong>Watch for launch week.</strong> Desktop brands often announce new printers in the weeks around the big shows, and older models get discounted.</li></ul>
<p class="next">Next: <a href="/best-3d-printers-for-beginners/">current beginner printers</a></p>''','Events')

# ---------- HOME ----------
home=f'''<section class="hero"><div class="wrap hgrid"><div class="htext"><p class="kicker">Desktop 3D printing, explained</p><h1 class="layered">Pick the right printer, find great models, and know which shows matter.</h1><p class="lead">Plain-English guides for people starting out with 3D printing. No spec-sheet worship, just what to buy for what you want to make.</p><p class="cta"><a class="btn big" href="/best-3d-printers-for-beginners/">Best beginner printers</a> <a class="ghost" href="/3d-printing-events-2027/">2027 events calendar</a></p></div><svg class="part" viewBox="0 0 360 300" role="img" aria-label="Illustration of a 3D print being built layer by layer under a printer nozzle"><rect x="10" y="280" width="340" height="12" rx="2" fill="#16191D"/><rect x="10" y="292" width="340" height="6" fill="#C9CED3"/><rect class="ly" style="animation-delay:0ms" x="55.0" y="262" width="250" height="11" rx="5.5" fill="#E2408A"/><rect class="ly" style="animation-delay:55ms" x="64.0" y="248" width="232" height="11" rx="5.5" fill="#E2408A"/><rect class="ly" style="animation-delay:110ms" x="72.5" y="234" width="215" height="11" rx="5.5" fill="#E2408A"/><rect class="ly" style="animation-delay:165ms" x="79.5" y="220" width="201" height="11" rx="5.5" fill="#3A63E8"/><rect class="ly" style="animation-delay:220ms" x="85.0" y="206" width="190" height="11" rx="5.5" fill="#3A63E8"/><rect class="ly" style="animation-delay:275ms" x="88.5" y="192" width="183" height="11" rx="5.5" fill="#3A63E8"/><rect class="ly" style="animation-delay:330ms" x="90.0" y="178" width="180" height="11" rx="5.5" fill="#F25C3B"/><rect class="ly" style="animation-delay:385ms" x="89.0" y="164" width="182" height="11" rx="5.5" fill="#F25C3B"/><rect class="ly" style="animation-delay:440ms" x="86.0" y="150" width="188" height="11" rx="5.5" fill="#F25C3B"/><rect class="ly" style="animation-delay:495ms" x="80.5" y="136" width="199" height="11" rx="5.5" fill="#17A398"/><rect class="ly" style="animation-delay:550ms" x="73.5" y="122" width="213" height="11" rx="5.5" fill="#17A398"/><rect class="ly" style="animation-delay:605ms" x="65.5" y="108" width="229" height="11" rx="5.5" fill="#17A398"/><rect class="ly" style="animation-delay:660ms" x="56.5" y="94" width="247" height="11" rx="5.5" fill="#FFC21A"/><rect class="ly" style="animation-delay:715ms" x="47.5" y="80" width="265" height="11" rx="5.5" fill="#FFC21A"/><rect class="ly" style="animation-delay:770ms" x="39.0" y="66" width="282" height="11" rx="5.5" fill="#FFC21A"/><g class="noz"><path d="M178 0v4" stroke="#FFC21A" stroke-width="3"/><rect x="152" y="2" width="52" height="30" rx="3" fill="#16191D"/><rect x="158" y="8" width="40" height="5" fill="#2b3036"/><rect x="158" y="18" width="40" height="5" fill="#2b3036"/><path d="M168 32h20l-6 18h-8z" fill="#9aa3ad"/><path d="M176 50h4v3h-4z" fill="#16191D"/></g></svg></div></section>
<div class="wrap"><section class="tiles" aria-label="Guides">
<a class="tile g1" href="/best-3d-printers-for-beginners/"><span class="spool" aria-hidden="true"></span><strong>Best printers for beginners</strong><span class="d">Seven picks by what you want to print.</span></a>
<a class="tile g2" href="/free-3d-model-sites/"><span class="spool" aria-hidden="true"></span><strong>Free model sites</strong><span class="d">Where to download free STL and 3MF files.</span></a>
<a class="tile g3" href="/pla-vs-petg/"><span class="spool" aria-hidden="true"></span><strong>PLA vs PETG</strong><span class="d">Which filament to use, and when.</span></a>
<a class="tile g4" href="/resin-vs-fdm/"><span class="spool" aria-hidden="true"></span><strong>Resin vs FDM</strong><span class="d">Which kind of printer suits you.</span></a>
<a class="tile g5" href="/3d-printing-events-2027/"><span class="spool" aria-hidden="true"></span><strong>Events 2027</strong><span class="d">Formnext, RAPID + TCT, TCT Asia and more.</span></a>
</section>
<section class="pickhome g1"><h2>If you only read one thing</h2><p>For most first-time buyers, a small self-calibrating printer like the <strong>Bambu Lab A1 Mini</strong> is the least frustrating start. Want ABS/ASA or a closed box around the printer? Go enclosed. Want colour? Get a multicolour bundle. <a href="/best-3d-printers-for-beginners/">See all seven picks</a>.</p></section></div>'''
pages['/']=shell('/','3D Live Event - Beginner 3D Printers, Free Models, Filament Guides & Events','Plain-English 3D printing guides: the best beginner printers, free model sites, PLA vs PETG, resin vs FDM, and the 2027 3D printing events calendar.',home,schema='<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebSite","name":"3D Live Event","url":"https://3dliveevent.com/"}</script>')
pages['/about/']=art('/about/','About 3D Live Event','About 3D Live Event','About 3D Live Event and how recommendations are made.','3D Live Event publishes plain-English guides to desktop 3D printing.','<p>Recommendations are based on manufacturer specifications, published reviews and community feedback, and are updated when new models ship. We do not claim hands-on tests we have not done.</p><p>The site earns money through affiliate links to printer and filament stores. That never decides a pick: the A1 Mini is our top beginner pick whether or not a commission exists.</p>','About')
pages['/privacy/']=art('/privacy/','Privacy | 3D Live Event','Privacy','Privacy policy.','This site has no accounts or forms.','<p>Affiliate links send you to the store, which may set its own cookies to credit the referral. See each store\'s own privacy policy.</p>','Privacy')

for x in os.listdir(OUT):
    if x in ('_src','.git','.gitignore'): continue
    p=os.path.join(OUT,x); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
for path,doc in pages.items():
    d=OUT+path; os.makedirs(d,exist_ok=True); open(d+'index.html','w').write(doc)
for k,(n,u) in GO.items():
    d=f'{OUT}/go/{k}'; os.makedirs(d,exist_ok=True)
    open(d+'/index.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta http-equiv="refresh" content="0;url={u}"><title>{n}</title><script>location.replace("{u}")</script></head><body><a href="{u}" rel="sponsored nofollow">Continue to {n}</a></body></html>')
shutil.copy(f'{OUT}/_src/style.css',f'{OUT}/style.css')
open(f'{OUT}/CNAME','w').write('3dliveevent.com\n')
open(f'{OUT}/robots.txt','w').write('User-agent: *\nDisallow: /go/\nSitemap: https://3dliveevent.com/sitemap.xml\n')
idx=[p for p in pages if p not in ('/privacy/',)]
open(f'{OUT}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>https://3dliveevent.com{p}</loc><lastmod>2026-11-25</lastmod></url>\n' for p in idx)+'</urlset>\n')
open(f'{OUT}/404.html','w').write(shell('/404.html','Not found | 3D Live Event','Page not found','<div class="wrap doc"><h1>That page is not here</h1><p><a href="/">Back to the guides</a></p></div>','noindex'))
open(f'{OUT}/admin.html','w').write('<!doctype html><meta http-equiv="refresh" content="0;url=/"><meta name="robots" content="noindex">')
print(len(pages),'pages')
