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
GUIDE={'/best-3d-printers-for-beginners/':'g1','/free-3d-model-sites/':'g2','/pla-vs-petg/':'g3','/resin-vs-fdm/':'g4','/3d-printing-events-2027/':'g5','/3d-print-troubleshooting/':'g4','/3d-printer-for-christmas-first-10-prints-2027/':'g5'}
MARK='<svg class="mark" viewBox="0 0 28 22" aria-hidden="true"><rect x="6" y="0" width="16" height="5" rx="2.5" fill="#FFC21A"/><rect x="3" y="8" width="22" height="5" rx="2.5" fill="currentColor"/><rect x="0" y="16" width="28" height="5" rx="2.5" fill="currentColor"/></svg>'
def shell(path,title,desc,body,robots='index,follow',schema=''):
    nav=''.join(f'<a href="{u}"{" aria-current=page" if u==path else ""}>{t}</a>' for u,t in NAV)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><meta name="robots" content="{robots}">
<link rel="canonical" href="https://3dliveevent.com{path}"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="/style.css">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="https://3dliveevent.com{path}"><meta property="og:type" content="website">{schema}
<meta name="google-site-verification" content="_e8fNGT1WvaHwjQWiyUq7QriEMZaTrY12DZD4188i48">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-6RJ8QTQE11"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-6RJ8QTQE11');</script>
</head><body class="{GUIDE.get(path,'g0')}">
<header class="bar"><div class="wrap"><a class="logo" href="/">{MARK}3D Live Event</a><nav>{nav}</nav></div></header>
<main>{body}</main>
<footer class="foot"><div class="wrap"><div><strong>3D Live Event</strong><p>Plain-English guides to desktop 3D printing: what to buy, where to find models, which filament to use, and which shows are worth the trip.</p></div><div><p>Some links are affiliate links. If you buy through them we may earn a commission at no extra cost to you. As an Amazon Associate we earn from qualifying purchases. It does not change what we recommend. Specs and prices change often, so check the maker's page before you buy.</p><p class="flinks"><a href="/about/">About</a> <a href="/affiliate-disclosure/">Affiliate disclosure</a> <a href="/privacy/">Privacy</a> <a href="/contact/">Contact</a></p></div></div></footer>
</body></html>'''
DISC='<p class="disc">We may earn a commission when you buy through links on this page, at no extra cost to you. <a href="/affiliate-disclosure/">How we make money</a>.</p>'
def art(path,title,h1,desc,lead,body,crumb,upd=None,disc=False):
    return shell(path,title,desc,f'''<div class="wrap doc"><p class="crumb"><a href="/">Home</a> / {crumb}</p><p class="kicker">Updated {upd or UPD}</p><h1 class="layered">{h1}</h1><div class="wall" aria-hidden="true"></div><p class="lead">{lead}</p>{DISC if disc else ''}{body}</div>''')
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
<p class="next">Next: <a href="/free-3d-model-sites/">where to find free models</a> · <a href="/pla-vs-petg/">which filament to start with</a> · <a href="/3d-print-troubleshooting/">fix a failed first print</a></p>''','Printers',disc=True)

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
<p class="next">Next: <a href="/resin-vs-fdm/">resin vs FDM</a> · <a href="/best-3d-printers-for-beginners/">best beginner printers</a> · <a href="/3d-print-troubleshooting/">fix stringing and warping</a></p>''','Filament',disc=True)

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
<p>'''+amz('resin 3D printer','Resin printers on Amazon')+' '+amz('resin 3D printer wash and cure station','Wash and cure stations on Amazon')+'''</p><p class="next">Next: <a href="/best-3d-printers-for-beginners/">best beginner FDM printers</a></p>''','Resin vs FDM',disc=True)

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


# ---------- TROUBLESHOOTING ----------
T=[('first-layer','Print will not stick to the bed','The first layer drags around, curls up or the print comes loose halfway through.',
 ['<strong>Clean the plate.</strong> Fingerprints are the number one cause. Wash a textured PEI plate with warm water and a drop of dish soap, rinse, dry, and stop touching the print area.',
  '<strong>Re-run calibration.</strong> On a self-levelling printer, run the full bed levelling or calibration routine again, especially after moving the printer.',
  '<strong>Check the first-layer squish.</strong> The first lines should be slightly flattened and touch each other. Round, separate lines mean the nozzle is too high (lower the Z-offset a little).',
  '<strong>Use the right bed temperature.</strong> Start from your slicer\'s profile for that filament (PLA is usually around 55-65 C on the bed).',
  '<strong>Glue stick as a backup.</strong> A thin layer helps small PLA parts hold on, and helps PETG release cleanly from smooth plates.']),
('warping','Corners lift and warp','The print sticks at first, then the corners curl up as the part gets taller.',
 ['<strong>Stop drafts.</strong> Air from a window, fan or air conditioner cools one side faster. Move the printer or use an enclosure.',
  '<strong>Add a brim.</strong> A few millimetres of brim gives corners more grip and peels off afterwards.',
  '<strong>Reduce part cooling for the first layers.</strong> Most slicer profiles already do this; check it was not set to full from layer one.',
  '<strong>Pick the right material.</strong> ABS and ASA warp on open printers almost every time. Use PLA or PETG, or move to an enclosed printer.']),
('stringing','Stringing and thin hairs between parts','Fine plastic threads stretch between separate parts of the print, like cobwebs.',
 ['<strong>Dry the filament.</strong> Damp filament strings badly, PETG and TPU especially. If it pops or crackles while printing, it is wet.',
  '<strong>Lower the nozzle temperature</strong> in 5 C steps, staying inside the range printed on the spool.',
  '<strong>Check retraction.</strong> Use your printer\'s default profile first. If you changed retraction settings, go back to the default before tuning further.',
  '<strong>Accept a little on PETG.</strong> A few wisps are normal and come off in seconds with a quick heat gun pass or a hobby knife.']),
('under-extrusion','Gaps, thin walls or missing layers','Walls look see-through, top layers have gaps, or the extruder clicks while printing.',
 ['<strong>Check the filament path.</strong> A tangled spool or filament that snags on the holder causes gaps mid-print.',
  '<strong>Clear a partial clog.</strong> Heat the nozzle and push filament through by hand, or use a cold pull or your printer\'s nozzle-cleaning routine.',
  '<strong>Do not print too fast or too cold.</strong> If you raised the speed, raise the temperature a little or go back to the profile defaults.',
  '<strong>Replace a worn nozzle.</strong> Nozzles wear out, quickly with glow-in-the-dark and carbon-fibre filaments. They are cheap to swap.']),
('layer-shift','Layers shifted sideways','Part of the print is offset, like a stack of coins pushed to one side.',
 ['<strong>Make sure nothing blocks the moving parts.</strong> Cables, the spool or a curled-up print can catch the print head.',
  '<strong>Check the belts.</strong> A loose belt skips. Most printers have a tension guide in the manual.',
  '<strong>Put the printer on a solid surface.</strong> Fast printers shake light tables, which can cause shifts.']),
('elephants-foot','Bottom edge bulges out','The first few millimetres of the part are wider than the rest, so parts do not fit together.',
 ['<strong>Raise the nozzle slightly</strong> if the first layer is squished very flat.',
  '<strong>Lower the bed temperature</strong> by 5 C.',
  '<strong>Use the slicer\'s elephant foot compensation</strong> setting, or add a small chamfer to the bottom edge in the model.']),
('spaghetti','Spaghetti mess in the middle of a print','The print fails and the printer keeps pushing out loose strands into the air.',
 ['<strong>Add supports for overhangs.</strong> Anything that hangs out beyond about 45 degrees needs support or a different print orientation.',
  '<strong>Check adhesion first.</strong> Most spaghetti starts with a part that came loose from the bed (see the first problem above).',
  '<strong>Turn on failure detection</strong> if your printer has a camera with print-failure detection, so it pauses before wasting a whole spool.'])]
toc=''.join(f'<li><a href="#{i}">{h}</a></li>' for i,h,*_ in T)
secs=''.join(f'<section class="pick" id="{i}"><h2>{h}</h2><p><em>What you see:</em> {w}</p><ol class="steps">{"".join(f"<li>{x}</li>" for x in fx)}</ol></section>' for i,h,w,fx in T)
pages['/3d-print-troubleshooting/']=art('/3d-print-troubleshooting/','3D Print Troubleshooting: Fix the 7 Most Common Beginner Problems','3D print troubleshooting for beginners','Fix the most common 3D printing problems: prints not sticking to the bed, warping, stringing, gaps, layer shifts, elephant\'s foot and spaghetti failures.',
'Almost every failed first print comes down to the same handful of problems, and most fixes cost nothing. Find what you are seeing below and work through the fixes in order, cheapest and most likely first.',
f'''<div class="summary"><h2>Jump to the problem</h2><ul>{toc}</ul></div>
<h2>Before you change any settings</h2><ul><li><strong>Change one thing at a time</strong> and print a small test, so you know what fixed it.</li><li><strong>Start from the printer maker's profile</strong> for your filament. Many beginner problems come from settings copied from somewhere else.</li><li><strong>Watch the first layer.</strong> It decides whether the rest of the print works. Stay for the first few minutes of every new print.</li></ul>
{secs}
<h2>Cheap things worth having</h2><p>None of these are required, but they solve most of the problems above for very little money: a glue stick for the bed, a spare textured PEI plate, a filament dryer or a sealed box with desiccant, and spare nozzles for your printer.</p>
<p>{amz("glue stick 3d printing","Glue sticks on Amazon")} {amz("textured PEI build plate","PEI plates on Amazon")} {amz("filament dryer box","Filament dryers on Amazon")}</p>
<h2>FAQ</h2><h3>Why does my first layer not stick?</h3><p>Usually a dirty build plate or a nozzle that is slightly too high. Wash the plate with soap and water, re-run calibration and check that the first lines are slightly flattened.</p><h3>How do I know if my filament is wet?</h3><p>It pops or crackles as it prints, strings far more than usual, and the surface looks rough or bubbly. Drying it for a few hours usually fixes all three.</p><h3>Is it the printer or the settings?</h3><p>On a modern self-calibrating printer it is almost always the filament, the plate or a changed setting. Reset to the default profile and print a known-good model before suspecting the hardware.</p>
<p class="next">Next: <a href="/pla-vs-petg/">which filament to use</a> · <a href="/best-3d-printers-for-beginners/">best beginner printers</a> · <a href="/free-3d-model-sites/">free models to practise on</a></p>''','Troubleshooting',upd='5 Dec 2026',disc=True)

# ---------- FIRST 10 PRINTS (Q-129) ----------
import re
f10=open(os.path.join(OUT,'_src','first-10-prints.html')).read()
f10=re.sub(r'\{\{amz:(.*?)\|(.*?)\}\}',lambda m:amz(m[1],m[2]),f10)
pages['/3d-printer-for-christmas-first-10-prints-2027/']=art('/3d-printer-for-christmas-first-10-prints-2027/','Got a 3D Printer for Christmas? First 10 Prints (2027 Plan)','Got a 3D printer for Christmas? Your first 10 prints (2027 beginner plan)','New 3D printer? Here are the first 10 prints to make in 2027, in order, with PLA settings, resin notes, the beginner mistakes to skip, and a 1-minute quiz.',
'The box is open, the printer is on the table, and you want to make something. Here is a sensible order for your first ten prints, what each one teaches you, the settings to start with, and the mistakes almost everyone makes in the first week.',
f10,'First 10 prints',upd='22 Dec 2026',disc=True)

# ---------- HOME ----------
# "New" strip (Q-129/Q-134/Q-137): quiz card + the 4 newest guides, by publish date. Add a row to PUB for every new guide.
# Plain internal links only: no JS, no affiliate links, no tracking.
SHOW_HOME_NEW_STRIP=True
HOME_CARD='/3d-printer-for-christmas-first-10-prints-2027/'
PUB=[# path, publish date, link text
('/3d-printer-for-christmas-first-10-prints-2027/','2026-12-22','Your first 10 prints'),
('/3d-print-troubleshooting/','2026-12-05','Fix the 7 most common beginner print problems'),
('/best-3d-printers-for-beginners/','2026-11-25','Best 3D printers for beginners: 7 picks by need'),
('/free-3d-model-sites/','2026-11-25','Where to download free 3D models'),
('/3d-printing-events-2027/','2026-11-25','3D printing events calendar for 2027'),
('/pla-vs-petg/','2026-11-25','PLA vs PETG: which filament to use'),
('/resin-vs-fdm/','2026-11-25','Resin vs FDM: which kind of printer suits you'),
]
def home_new():
    from datetime import date
    if not SHOW_HOME_NEW_STRIP: return ''
    for p,_,_ in PUB: assert p in pages, p
    def d(x): y=date.fromisoformat(x); return f'{y.day} {y:%b %Y}'
    top=sorted((r for r in PUB if r[0]!=HOME_CARD),key=lambda r:r[1],reverse=True)[:4]
    li=''.join(f'<li><a href="{p}">{t}</a> <time datetime="{x}">{d(x)}</time></li>' for p,x,t in top)
    return f'''<section class="homenew" aria-labelledby="homenew-h"><h2 id="homenew-h">New on 3D Live Event</h2><div class="hn"><a class="hncard" href="{HOME_CARD}"><strong>New printer? Your first 10 prints for 2027</strong><span>What to print first on your FDM or resin printer, with settings and a 1-minute quiz.</span></a><ul>{li}</ul></div></section>
'''
home=f'''<section class="hero"><div class="wrap hgrid"><div class="htext"><p class="kicker">Desktop 3D printing, explained</p><h1 class="layered">Pick the right printer, find great models, and know which shows matter.</h1><p class="lead">Plain-English guides for people starting out with 3D printing. No spec-sheet worship, just what to buy for what you want to make.</p><p class="cta"><a class="btn big" href="/best-3d-printers-for-beginners/">Best beginner printers</a> <a class="ghost" href="/3d-printing-events-2027/">2027 events calendar</a></p></div><svg class="part" viewBox="0 0 360 300" role="img" aria-label="Illustration of a 3D print being built layer by layer under a printer nozzle"><rect x="10" y="280" width="340" height="12" rx="2" fill="#16191D"/><rect x="10" y="292" width="340" height="6" fill="#C9CED3"/><rect class="ly" style="animation-delay:0ms" x="55.0" y="262" width="250" height="11" rx="5.5" fill="#E2408A"/><rect class="ly" style="animation-delay:55ms" x="64.0" y="248" width="232" height="11" rx="5.5" fill="#E2408A"/><rect class="ly" style="animation-delay:110ms" x="72.5" y="234" width="215" height="11" rx="5.5" fill="#E2408A"/><rect class="ly" style="animation-delay:165ms" x="79.5" y="220" width="201" height="11" rx="5.5" fill="#3A63E8"/><rect class="ly" style="animation-delay:220ms" x="85.0" y="206" width="190" height="11" rx="5.5" fill="#3A63E8"/><rect class="ly" style="animation-delay:275ms" x="88.5" y="192" width="183" height="11" rx="5.5" fill="#3A63E8"/><rect class="ly" style="animation-delay:330ms" x="90.0" y="178" width="180" height="11" rx="5.5" fill="#F25C3B"/><rect class="ly" style="animation-delay:385ms" x="89.0" y="164" width="182" height="11" rx="5.5" fill="#F25C3B"/><rect class="ly" style="animation-delay:440ms" x="86.0" y="150" width="188" height="11" rx="5.5" fill="#F25C3B"/><rect class="ly" style="animation-delay:495ms" x="80.5" y="136" width="199" height="11" rx="5.5" fill="#17A398"/><rect class="ly" style="animation-delay:550ms" x="73.5" y="122" width="213" height="11" rx="5.5" fill="#17A398"/><rect class="ly" style="animation-delay:605ms" x="65.5" y="108" width="229" height="11" rx="5.5" fill="#17A398"/><rect class="ly" style="animation-delay:660ms" x="56.5" y="94" width="247" height="11" rx="5.5" fill="#FFC21A"/><rect class="ly" style="animation-delay:715ms" x="47.5" y="80" width="265" height="11" rx="5.5" fill="#FFC21A"/><rect class="ly" style="animation-delay:770ms" x="39.0" y="66" width="282" height="11" rx="5.5" fill="#FFC21A"/><g class="noz"><path d="M178 0v4" stroke="#FFC21A" stroke-width="3"/><rect x="152" y="2" width="52" height="30" rx="3" fill="#16191D"/><rect x="158" y="8" width="40" height="5" fill="#2b3036"/><rect x="158" y="18" width="40" height="5" fill="#2b3036"/><path d="M168 32h20l-6 18h-8z" fill="#9aa3ad"/><path d="M176 50h4v3h-4z" fill="#16191D"/></g></svg></div></section>
<div class="wrap">{home_new()}<section class="tiles" aria-label="Guides">
<a class="tile g1" href="/best-3d-printers-for-beginners/"><span class="spool" aria-hidden="true"></span><strong>Best printers for beginners</strong><span class="d">Seven picks by what you want to print.</span></a>
<a class="tile g2" href="/free-3d-model-sites/"><span class="spool" aria-hidden="true"></span><strong>Free model sites</strong><span class="d">Where to download free STL and 3MF files.</span></a>
<a class="tile g3" href="/pla-vs-petg/"><span class="spool" aria-hidden="true"></span><strong>PLA vs PETG</strong><span class="d">Which filament to use, and when.</span></a>
<a class="tile g4" href="/resin-vs-fdm/"><span class="spool" aria-hidden="true"></span><strong>Resin vs FDM</strong><span class="d">Which kind of printer suits you.</span></a>
<a class="tile g5" href="/3d-printing-events-2027/"><span class="spool" aria-hidden="true"></span><strong>Events 2027</strong><span class="d">Formnext, RAPID + TCT, TCT Asia and more.</span></a>
<a class="tile g4" href="/3d-print-troubleshooting/"><span class="spool" aria-hidden="true"></span><strong>Fix a failed print</strong><span class="d">Bed adhesion, warping, stringing and more.</span></a>
</section>
<section class="pickhome g1"><h2>If you only read one thing</h2><p>For most first-time buyers, a small self-calibrating printer like the <strong>Bambu Lab A1 Mini</strong> is the least frustrating start. Want ABS/ASA or a closed box around the printer? Go enclosed. Want colour? Get a multicolour bundle. <a href="/best-3d-printers-for-beginners/">See all seven picks</a>.</p></section></div>'''
pages['/']=shell('/','3D Live Event - Beginner 3D Printers, Free Models & Events','Plain-English 3D printing guides: the best beginner printers, free model sites, PLA vs PETG, resin vs FDM, and the 2027 3D printing events calendar.',home,schema='<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebSite","name":"3D Live Event","url":"https://3dliveevent.com/"}</script>')
D='4 Dec 2026'
pages['/about/']=art('/about/','About 3D Live Event','About 3D Live Event','Who runs 3D Live Event, how printer and filament picks are made, and how the site is funded.','3D Live Event publishes plain-English guides to desktop 3D printing for people buying their first or second printer.',
'''<h2>Who runs the site</h2><p>3D Live Event is an independent site run by Adam S. under Traffic Goat, a small digital publishing studio. It is not owned by, or paid to promote, any printer or filament maker.</p>
<h2>How picks are made</h2><ul><li><strong>Sources:</strong> manufacturer specifications, published reviews and long-running community threads (Reddit, maker forums and model-site "makes").</li><li><strong>No fake testing claims:</strong> we do not say we tested a printer by hand unless we did.</li><li><strong>Picked by job, not by spec sheet:</strong> each printer is listed for the kind of printing it suits best.</li><li><strong>Kept current:</strong> pages are reviewed when new models ship or prices move, and the "Updated" date at the top of each guide shows the last review.</li></ul>
<h2>How the site is funded</h2><p>Some links on the site are affiliate links. If you buy through them, the store may pay us a commission at no extra cost to you. Commissions never decide a pick: the A1 Mini is our top beginner pick whether or not a commission exists. Full details are on the <a href="/affiliate-disclosure/">affiliate disclosure</a> page.</p>
<h2>Corrections and contact</h2><p>Spotted a wrong spec, a dead link or an outdated price? Tell us on the <a href="/contact/">contact page</a> and we will fix it.</p>''','About',upd=D)
pages['/affiliate-disclosure/']=art('/affiliate-disclosure/','Affiliate Disclosure | 3D Live Event','Affiliate disclosure','How 3D Live Event earns money from affiliate links, which stores we may link to, and how that affects (and does not affect) our recommendations.','3D Live Event is free to read. It is paid for by affiliate commissions, and this page explains exactly how that works.',
'''<h2>What an affiliate link is</h2><p>Some links on this site, such as "Check price on Amazon" and "Buy from" buttons, are affiliate links. If you click one and then buy something, the store may pay us a small commission. The price you pay is the same as if you went to the store directly.</p>
<h2>Who we may earn from</h2><ul><li><strong>Amazon:</strong> as an Amazon Associate we earn from qualifying purchases.</li><li><strong>Printer and filament makers and their affiliate networks:</strong> for example Bambu Lab, Creality, Elegoo, Anycubic, Prusa Research and Sovol, where we are accepted into their programs. Some "Buy from" buttons go to the maker's own store through a short /go/ link on this site so we can keep the destination up to date.</li></ul>
<h2>What affiliate links do not change</h2><ul><li>Which products we recommend, or the order we list them in.</li><li>What we say about a product's weak spots. Every pick has a "Watch out" list.</li><li>Whether we link to free resources. Many of our recommendations, like the free model sites, earn us nothing.</li></ul>
<h2>Labelling</h2><p>Guides that contain affiliate links say so near the top of the page, and every page repeats it in the footer. Affiliate links are marked rel="sponsored" for search engines.</p>
<h2>Questions</h2><p>If anything here is unclear, ask us on the <a href="/contact/">contact page</a>.</p>''','Affiliate disclosure',upd=D)
pages['/contact/']=art('/contact/','Contact | 3D Live Event','Contact','How to contact 3D Live Event about corrections, partnerships or anything else.','The quickest way to reach us is email.',
'''<p class="mail"><strong>Email:</strong> <a href="mailto:trafficgoathq@gmail.com?subject=3D%20Live%20Event">trafficgoathq@gmail.com</a></p>
<h2>What to write to us about</h2><ul><li><strong>Corrections:</strong> a wrong spec, an outdated price or a broken link. Please include the page address.</li><li><strong>Brands and affiliate programs:</strong> partnership or program questions. We do not accept payment for placement in our picks.</li><li><strong>Event organisers:</strong> date changes or new shows for the events calendar.</li></ul>
<p>We usually reply within two working days. 3D Live Event is run by Adam S. under Traffic Goat.</p>''','Contact',upd=D)
pages['/privacy/']=art('/privacy/','Privacy Policy | 3D Live Event','Privacy policy','Privacy policy for 3D Live Event: what we collect, Google Analytics cookies, affiliate links and how to contact us.','Short version: we do not run accounts, forms or ads. We use Google Analytics to count visits, and we do not ask for your name, email or any other personal details.',
'''<h2>What we collect</h2><p>The site has no accounts, sign-up forms or comments. We use Google Analytics 4 to see how many people visit, which pages they read, roughly where they are (country or city level) and what kind of device they use. We use this only to improve the guides. Quiz answers stay in your browser and are not saved or sent.</p><p>The hosting provider (GitHub Pages) may keep standard server logs, such as IP addresses, for security; see GitHub's privacy statement.</p>
<h2>Cookies</h2><p>Google Analytics sets cookies in your browser (named _ga and _ga_ followed by an ID) to tell one visit from another. You can block or delete them in your browser settings, or install <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">Google\'s Analytics opt-out add-on</a>. The site works the same without them. See <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">how Google uses this data</a>.</p><p>Pages also load fonts from Google Fonts, which receives your IP address to deliver them.</p>
<h2>Affiliate links</h2><p>When you click an affiliate link, you leave this site and the store (for example Amazon or a printer maker) may set its own cookies to credit the referral. Their privacy policies apply from that point. See our <a href="/affiliate-disclosure/">affiliate disclosure</a>.</p>
<h2>Email</h2><p>If you email us, we use your message only to reply, and we do not add you to any list.</p>
<h2>Contact</h2><p>Privacy questions: see the <a href="/contact/">contact page</a>.</p>''','Privacy',upd='22 Dec 2026')

for x in os.listdir(OUT):
    if x in ('_src','.git','.gitignore'): continue
    p=os.path.join(OUT,x); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
for path,doc in pages.items():
    d=OUT+path; os.makedirs(d,exist_ok=True); open(d+'index.html','w').write(doc)
for k,(n,u) in GO.items():
    d=f'{OUT}/go/{k}'; os.makedirs(d,exist_ok=True)
    open(d+'/index.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta http-equiv="refresh" content="0;url={u}"><title>{n}</title><script>location.replace("{u}")</script></head><body><a href="{u}" rel="sponsored nofollow">Continue to {n}</a></body></html>')
shutil.copy(f'{OUT}/_src/style.css',f'{OUT}/style.css')
open(f'{OUT}/CNAME','w').write('3dliveevent.com')
open(f'{OUT}/robots.txt','w').write('User-agent: *\nDisallow: /go/\nSitemap: https://3dliveevent.com/sitemap.xml\n')
idx=[p for p in pages]
LM={'/':'2027-01-17','/about/':'2026-12-04','/affiliate-disclosure/':'2026-12-04','/contact/':'2026-12-04','/privacy/':'2026-12-22','/3d-printer-for-christmas-first-10-prints-2027/':'2026-12-22','/best-3d-printers-for-beginners/':'2026-12-05','/pla-vs-petg/':'2026-12-05','/resin-vs-fdm/':'2026-12-04','/3d-print-troubleshooting/':'2026-12-05'}
open(f'{OUT}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>https://3dliveevent.com{p}</loc><lastmod>{LM.get(p,"2026-11-25")}</lastmod></url>\n' for p in idx)+'</urlset>\n')
open(f'{OUT}/404.html','w').write(shell('/404.html','Not found | 3D Live Event','Page not found','<div class="wrap doc"><h1>That page is not here</h1><p><a href="/">Back to the guides</a></p></div>','noindex'))
open(f'{OUT}/admin.html','w').write('<!doctype html><meta http-equiv="refresh" content="0;url=/"><meta name="robots" content="noindex">')
print(len(pages),'pages')
