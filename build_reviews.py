# Builds the Home Painters Pro reviews page for GitHub Pages.
# Reviews: the Google Business Profile, read 2026-12-06 (get_business_profile_reviews), word for word.
import html, json, os, shutil, sys
from datetime import datetime

OUT = sys.argv[1]
SITE = 'https://www.homepainterspro.ca'
GOOGLE = 'https://www.google.com/maps?cid=10611319187557210039'
WRITE = 'https://g.page/r/CbdXonSU-kKTEBM/review'
PHONE, TEL = '(416) 875-8706', '+14168758706'

R = {  # reviewer -> (created, text)
 'Jason': ('2026-11-26', ''),
 'Dave Calaminici': ('2026-10-23', 'A++ Very knowledgeable and honest. Would highly recommend'),
 'Sandro Dipic': ('2026-09-16', 'Will use again'),
 'Neve Dowey': ('2026-08-23', 'Chad and his Team have always done an excellent job for all the clients I have referred them to. They are prompt in replying and honest about the work involved so there are no surprises for the client. Excellent work!'),
 'Sonia Dowey': ('2026-08-21', 'I couldn’t be happier with the painting that the team did!  Their attention to detail is amazing.  They were courteous, answered emails and messages right away and completely transformed my space.  I strongly recommend Chad and team for any of your painting projects!'),
 'Matthew Lymer': ('2026-08-12', 'I needed a 1 bedroom condo painted in a very short timeframe, Chad was able to accommodate it in his schedule and a couple days later it was started and done.\n\nThe pricing was great, and they were very expedient about their work.\n\nThe end result was crisp and clean, he went above and beyond to ensure a few items not specifically requested for were addressed to give us a holistic result.  A lot of the walls had very large blemishes and required patching, and the result he provided was seamless.\n\nI’m glad I went with them.'),
 'Amoy Warren': ('2026-08-10', 'The painters did an excellent job painting my condo. They were on time, professional, friendly, very knowledgeable and experienced. I was very pleased with their services and would recommend them to my relatives and friends.'),
 'D Bingham': ('2026-08-10', 'We are extremely pleased with our experience with Home Painters Pro and with the transformation of the exterior of our home.\n\nWe first met with Chad when he came to our home to discuss the work we wanted done and provide us with a quote. From that initial meeting, Chad was attentive to what we were looking for and took the time to understand the different areas of the house that needed attention.\n\nToday we had the pleasure of meeting and working with his partner, Ish. It was immediately apparent how knowledgeable and experienced he is when it comes to painting, preparation and the different surfaces of a home.\n\nWhat impressed us most was the dedication and attention to detail shown by both Chad and Ish. Throughout the day, they continually made sure we were happy with how everything was progressing and that the finished result was what we wanted.\n\nOur home required quite a variety of exterior work, including the Tudor-style trim, stucco, garage door, front entrance and older metal basement window frames. We particularly appreciated the care taken with the basement windows, where existing rust needed to be properly addressed and treated rather than simply painted over.\n\nThe new colour combination and workmanship have completely refreshed the appearance of our home, and we couldn’t be happier with the result.\n\nIt is wonderful to work with people who clearly take pride in what they do and genuinely care that their customers are happy. We would not hesitate to recommend Chad, Ish and Home Painters Pro.\n\nThank you both for all your hard work and for making sure we were happy every step of the way!'),
 'Joseph Tran': ('2026-07-14', 'They came by and helped me paint the inside of my laneway house. Very quick with the 3 person team. Thanks Chad and team for the speed and price.'),
 'Abtin Tarahi': ('2026-05-16', "Just bought a house in Etobicoke and honestly the paint was one of the first things that needed to go. A friend recommended Home Painters Pro and I'm glad I listened. They came in, got it done. Looks way better than I expected. Would use them again."),
 'France Lebel': ('2026-05-11', 'Home Painters Pro/Chad were a dream to work with. I had a condo turn over and a week to get it painted before the new tenants moved in. They were able to squeeze us in, patch paint and suggest some ways to enhance the work (painting ceilings that probably had not been painted in 15 years) to really maximize the "refresh". They did exceptional work, the communication was 10/10 and finished the project on time. Thank you so much Chad! The tenants are super happy! I highly recommend!!'),
 'A R': ('2025-12-15', "I highly recommend this painter! He was professional, punctual, and incredibly friendly throughout the entire job. The quality of work was flawless, the pricing was very fair, and he left my condo spotless when finished. It's rare to find someone who delivers excellent results and is also a pleasure to work with. I couldn't be happier with how my place looks!"),
 'Lisa de Nikolits': ('2025-12-12', 'I highly recommend Home Painters Pro. They met a tight deadline, didn’t stop a snowstorm from delaying them and delivered superb work with excellent quality and attention to detail. They also gave really good advice on which paint textures would be optimal and pointed out aesthetic aspects that really enhanced the look of our apartment. Personable and knowledgeable, Home Painters Pro is five stars all the way.'),
 'Chris Spyropoulos': ('2025-11-20', "Hiring Home Painters Pro to paint my downtown Toronto condo couldn't have been simpler and the results were excellent. Thanks again!"),
 'Saead S': ('2025-11-13', 'Professional painters, relalibe for a good painting renatl unit in down town area.'),
 'Rekha Mehta': ('2025-11-13', 'I had an amazing experience working with Home Painters Pro. They are very friendly, approachable, and professional. The quality of their work is excellent — they helped me choose the right colors, fixed all the imperfections in my condo, and painted everything beautifully. What really stood out was their high standards and follow-up after the job was done — they didn’t just disappear once the work was finished. I truly appreciate their care and dedication. Highly recommend them to anyone looking for a reliable and skilled painter!'),
 'Clifford Simon': ('2025-05-10', 'Home Painters Pro is the best.  I have been using this company for over 8 years now and have been extremely satisfied with the services provided. Chad (owner) is quick to respond to my requests for new work and flexible to meet to review a new project.  This is great for people who have busy commitments elsewhere but need painting jobs done quickly.\nThe painted condos, apartments etc always look fresh and new and the work is done neatly and everything is cleaned up when the job is finished.\nThere must be a reason that I keep coming back to Chad and this is it...\nNo need to look elsewhere if you need a painting job done professionally.'),
 'Mel V': ('2025-04-12', 'Chad is meticulous and does a great paint job! He is helpful and collaborative and it was a great experience to work with him.'),
 'Lara Ghrawy': ('2025-04-06', 'I hired Chad to paint my condo on a last-minute call. He showed up and was very helpful. He and his partner completed the painting of the area in 1 day and delivered a nicely finished paint job.\nDefinitely recommend them. They’re pros 👍🏻'),
 "Russ D'Abreu": ('2025-04-02', 'Chad painted our condo when we lived in Richmond Hill and did an amazing job in just 2 days. I would highly recommend using Home Painters Pro for your painting needs.'),
 'Yas Fuels': ('2025-03-27', 'We recently hired Chad the painter for a painting job, and we couldn’t be happier with the results! They were professional, punctual, and paid great attention to detail. The quality of their work exceeded our expectations, and they left everything clean and tidy. Highly recommend them for anyone looking for a reliable and skilled painter! Tariq Sundhu'),
 'Felix Fung': ('2025-03-19', 'I had a really great experience working with Chad! I have used Chad’s painting services twice now and been very happy with the results! Chad is very personable, efficient, honest and helpful. His work is exceptional and shows care and attention to details. I would highly recommend Chad if you’re looking for a painter!'),
 'Mohsen Keshtkar': ('2025-03-08', 'I love these painters. They did amazing job on my condo. 15 years old condo looked brand new that I sold it very high price.'),
 'Tony Iskandar': ('2025-03-07', 'I hired Home Painters Pro to do redo my basement because of the wall destructions when upgrading my AC unit. Chad did an amazing job! The work was top-notch, completed on time and for the discussed amount. He was professional throughout. —highly recommend him to anyone needing a skilled painter with fair pricing.'),
}

GROUPS = [
 ('condo', 'Condo and apartment painting reviews',
  'Condo work in these reviews: one-bedroom repaints, units turned over between tenants, and a condo painted before a sale.',
  [('Condo painting in Toronto', '/services/condo-painting-toronto/'), ('What it costs to paint a condo', '/blogs/cost-to-paint-condo-toronto/')],
  ['Amoy Warren', 'France Lebel', 'A R', 'Lisa de Nikolits', 'Chris Spyropoulos', 'Saead S', 'Rekha Mehta', 'Lara Ghrawy', "Russ D'Abreu", 'Mohsen Keshtkar']),
 ('house', 'House, exterior and basement painting reviews',
  'Houses across the GTA: a full exterior with stucco, trim and rusted window frames, a laneway house, a new house in Etobicoke and a basement after HVAC work.',
  [('Exterior painting', '/services/exterior-painting-toronto/'), ('House painting', '/services/house-painting-toronto/'), ('Interior painting', '/services/interior-painting-toronto/')],
  ['D Bingham', 'Joseph Tran', 'Abtin Tarahi', 'Tony Iskandar']),
 ('repeat', 'Repeat clients and referrals',
  'Clients who came back, and people who send their own clients to us.',
  [('Get a quote', '/quote/')],
  ['Clifford Simon', 'Felix Fung', 'Neve Dowey', 'Sandro Dipic']),
 ('more', 'More Google reviews',
  'The rest of our Google reviews, newest first.',
  [('All our painting services', '/services/')],
  ['Sonia Dowey', 'Dave Calaminici', 'Mel V', 'Yas Fuels', 'Jason']),
]
HERO = 'Matthew Lymer'  # the review taped up in the first viewport
assert sorted([HERO] + [n for g in GROUPS for n in g[4]]) == sorted(R), 'every review exactly once'

CONTRIB = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'contrib.json')))
assert sorted(CONTRIB) == sorted(R), 'a profile link per reviewer'

# ---- page ----------------------------------------------------------------
e = lambda s: html.escape(s, quote=True)
month = lambda d: datetime.strptime(d, '%Y-%m-%d').strftime('%B %Y')
BANDS = {'condo': '#cdd6d8', 'house': '#ccd5c2', 'repeat': '#e2cdbd', 'more': '#e4dcc4'}

STARS = '<span class="stars" role="img" aria-label="5 out of 5 stars">' + '<svg aria-hidden="true"><use href="#star"/></svg>' * 5 + '</span>'
ORDER = [HERO] + [n for g in GROUPS for n in g[4]]
RID = {n: f'r{i + 1}' for i, n in enumerate(ORDER)}

def body(text):
    if not text:
        return '<p class="none">Rated 5 stars, no written review.</p>'
    return ''.join(f'<p>{e(p).replace(chr(10), "<br>")}</p>' for p in text.split('\n\n'))

def who(name):
    return (f'<a class="who" href="https://www.google.com/maps/contrib/{CONTRIB[name]}/reviews" '
            f'rel="nofollow noopener" title="{e(name)} on Google Maps">{e(name)}</a>')

def review(name):
    d, text = R[name]
    return (f'<article class="review" id="{RID[name]}"><header>{who(name)}{STARS}</header>'
            f'<div class="text">{body(text)}</div>'
            f'<footer><time datetime="{d}">{month(d)}</time> · Google review</footer></article>')

def tape(text, cls=''):
    return f'<span class="tape {cls}">{e(text)}</span>'

sections = ''
for gid, title, lead, links, names in GROUPS:
    lk = ''.join(f'<li><a href="{SITE}{u}">{e(t)}</a></li>' for t, u in links)
    sections += (f'<section class="group" id="{gid}" aria-labelledby="{gid}-h" style="--band:{BANDS[gid]}">'
                 f'<span class="tape pin" aria-hidden="true"></span><div class="band"><div class="band-in">'
                 f'<h2 id="{gid}-h">{e(title)}</h2><p class="lead">{e(lead)}</p>'
                 f'<ul class="more">{lk}</ul></div></div>'
                 f'<div class="list">{"".join(review(n) for n in names)}</div></section>')

marks = ''.join(f'<li><a href="#{RID[n]}" tabindex="-1" title="Review {i + 1} of {len(ORDER)}: {e(n)}"></a></li>' for i, n in enumerate(ORDER))
hd, ht = R[HERO]
n = len(R)
newest = month(max(d for d, _ in R.values()))

CSS = r'''
@font-face{font-family:"Barlow Condensed";font-weight:600;font-display:swap;src:url("fonts/barlow-condensed-600-latin.woff2") format("woff2")}
@font-face{font-family:"Barlow Condensed";font-weight:800;font-display:swap;src:url("fonts/barlow-condensed-800-latin.woff2") format("woff2")}
@font-face{font-family:"Barlow";font-weight:400;font-display:swap;src:url("fonts/barlow-400-latin.woff2") format("woff2")}
@font-face{font-family:"Barlow";font-weight:600;font-display:swap;src:url("fonts/barlow-600-latin.woff2") format("woff2")}
@font-face{font-family:"Permanent Marker";font-weight:400;font-display:swap;src:url("fonts/permanent-marker-400-latin.woff2") format("woff2")}
:root{
  --wall:#f2f3ef; --wall-2:#e9eae4; --ink:#20242a; --ink-2:#4a5049; --tape:#58a8e6; --tape-edge:#7dbcec;
  --paint:#2f5d4a; --paint-hi:#264d3d; --canvas:#d8d0bf; --canvas-ink:#3a362e;
  --display:"Barlow Condensed","Arial Narrow",sans-serif; --text:"Barlow",system-ui,sans-serif; --marker:"Permanent Marker","Barlow Condensed",sans-serif;
  --ease:cubic-bezier(.16,1,.3,1);
  --torn:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 8 100' preserveAspectRatio='none'%3E%3Cpath d='M8 0V100H1L3 90 0 80 3 70 1 60 4 50 1 40 3 30 0 20 3 10 1 0Z'/%3E%3C/svg%3E");
  --torn-r:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 8 100' preserveAspectRatio='none'%3E%3Cpath d='M0 0V100H7L5 90 8 80 5 70 7 60 4 50 7 40 5 30 8 20 5 10 7 0Z'/%3E%3C/svg%3E");
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:88px;scrollbar-color:var(--ink-2) var(--wall-2)}
body{margin:0;background:var(--wall);color:var(--ink);font:400 1.0625rem/1.65 var(--text);-webkit-font-smoothing:antialiased;
  /* roller laps on a primed wall: wide, faint vertical passes */
  background-image:repeating-linear-gradient(90deg,rgba(255,255,255,0) 0,rgba(255,255,255,.2) 160px,rgba(255,255,255,0) 320px,rgba(255,255,255,0) 520px),repeating-linear-gradient(90deg,rgba(32,36,42,0) 0,rgba(32,36,42,.016) 250px,rgba(32,36,42,0) 470px,rgba(32,36,42,0) 740px)}
::selection{background:var(--tape);color:var(--ink)}
a{color:var(--ink);text-underline-offset:.22em;text-decoration-thickness:1px}
a:hover{color:var(--paint)}
:focus-visible{outline:3px solid var(--tape);outline-offset:3px}
img{display:block}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}

/* tape: the only labels and holders on the wall */
.tape{display:inline-block;background:var(--tape);color:var(--ink);font:400 1.05rem/1 var(--marker);padding:.55em 1.1em .5em;
  box-shadow:0 1px 0 var(--tape-edge) inset,0 2px 4px rgba(32,36,42,.14);
  -webkit-mask:var(--torn) left/8px 100% no-repeat,linear-gradient(#000 0 0) center/calc(100% - 15px) 100% no-repeat,var(--torn-r) right/8px 100% no-repeat;
          mask:var(--torn) left/8px 100% no-repeat,linear-gradient(#000 0 0) center/calc(100% - 15px) 100% no-repeat,var(--torn-r) right/8px 100% no-repeat}

/* header with the 24-mark index */
.top{position:sticky;top:0;z-index:5;background:rgba(242,243,239,.94);border-bottom:1px solid rgba(32,36,42,.12)}
.top-in{max-width:1240px;margin:0 auto;padding:10px clamp(16px,4vw,40px);display:flex;align-items:center;gap:clamp(12px,3vw,32px)}
.top img{height:34px;width:auto}
.idx{flex:1;display:flex;align-items:center;gap:6px;justify-content:center}
.idx ol{list-style:none;margin:0;padding:0;display:flex;gap:4px}
.idx a{display:block;width:6px;height:18px;background:rgba(32,36,42,.16);transition:background .25s,height .25s var(--ease)}
.idx li:nth-child(5n) a{height:24px}
.idx a:hover{background:var(--ink-2)}
.idx a[aria-current="true"]{background:var(--tape);height:28px}
.idx-label{font:600 .8rem/1 var(--display);letter-spacing:.06em;text-transform:uppercase;color:var(--ink-2);white-space:nowrap}
.swatch{display:inline-flex;align-items:center;gap:.6em;color:#fff;text-decoration:none;font:600 1.05rem/1 var(--display);
  letter-spacing:.06em;text-transform:uppercase;padding:.95em 1.4em;box-shadow:0 2px 6px rgba(32,36,42,.18);
  /* a cut-in line inside the edge, and a second coat that rolls on from the left on hover */
  background:linear-gradient(var(--paint-hi),var(--paint-hi)) left/0% 100% no-repeat,var(--paint);outline:1px solid rgba(255,255,255,.22);outline-offset:-5px;
  transition:background-size .45s var(--ease),box-shadow .2s}
.swatch:hover{background-size:100% 100%;color:#fff;box-shadow:0 4px 12px rgba(32,36,42,.24)}
.swatch:focus-visible{outline:3px solid var(--tape);outline-offset:3px}
.swatch.small{font-size:.9rem;padding:.75em 1em}
.swatch svg{width:1em;height:1em}

/* first viewport */
.hero{max-width:1240px;margin:0 auto;padding:clamp(28px,6vw,72px) clamp(16px,4vw,40px) clamp(40px,7vw,88px);display:grid;gap:clamp(32px,5vw,72px);grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);align-items:start}
h1{font:800 clamp(3rem,8.4vw,6rem)/.9 var(--display);text-transform:uppercase;letter-spacing:-.01em;margin:0 0 .3em;text-wrap:balance}
.rating{display:flex;flex-wrap:wrap;align-items:center;gap:14px;margin:0 0 22px}
.rating .tape{font-size:1.2rem;transform:rotate(-1.5deg)}
.stars{display:inline-flex;gap:3px;color:var(--ink)}
.stars svg{width:15px;height:15px;fill:currentColor}
.intro{max-width:58ch;color:var(--ink-2);margin:0 0 28px;font-size:1.125rem}
.intro a{color:var(--ink)}
.actions{display:flex;flex-wrap:wrap;align-items:center;gap:14px 26px}
.actions .swatch{font-size:1.3rem}
.call{display:inline-flex;align-items:center;gap:.5em;font:600 1.15rem/1 var(--display);letter-spacing:.04em;text-transform:uppercase;text-decoration:none}
.call svg{width:1.1em;height:1.1em}
.ongoogle{flex-basis:100%;font-size:.98rem;color:var(--ink-2)}
.note{position:relative;background:#fff;padding:44px clamp(22px,3vw,36px) 28px;box-shadow:0 1px 2px rgba(32,36,42,.08),0 14px 34px rgba(32,36,42,.12);transform:rotate(1.2deg);margin-top:18px}
.note>.tape.hold{position:absolute;top:-14px;left:50%;width:132px;height:30px;padding:0;transform:translateX(-50%) rotate(-3deg)}
.note .review{margin:0;padding:0;border:0}

/* the cut line and the sections */
.groups{max-width:1240px;margin:0 auto;padding:0 clamp(16px,4vw,40px)}
.group{display:grid;grid-template-columns:minmax(0,22rem) minmax(0,1fr);border-top:2px solid var(--ink)}
.band{background:var(--band)}
.band-in{position:sticky;top:64px;padding:48px 32px 40px}
.group{position:relative}
.group>.tape.pin{position:absolute;top:-12px;left:22px;width:96px;height:26px;padding:0;transform:rotate(-4deg);z-index:1}
h2{font:800 clamp(1.8rem,3vw,2.4rem)/1 var(--display);text-transform:uppercase;letter-spacing:-.005em;margin:0 0 .5em;text-wrap:balance}
.lead{margin:0 0 20px;color:var(--ink)}
.more{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.more a{font:600 1rem/1.3 var(--display);letter-spacing:.04em;text-transform:uppercase}
.list{border-left:1px solid var(--ink);padding:8px 0 24px clamp(24px,4vw,64px)}
.review{padding:34px 0;border-bottom:1px solid rgba(32,36,42,.14);max-width:68ch}
.list .review:last-child{border-bottom:0}
.review header{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:6px 16px;margin:0 0 10px}
.who{font:800 1.45rem/1.1 var(--display);text-transform:uppercase;letter-spacing:.01em;text-decoration:none}
.who:hover{text-decoration:underline}
.review .text p{margin:0 0 .75em}
.review .none{color:var(--ink-2);font-style:italic}
.review footer{font:600 .85rem/1 var(--display);letter-spacing:.06em;text-transform:uppercase;color:var(--ink-2)}

/* drop cloth close */
.cloth{margin-top:clamp(56px,8vw,96px);background-color:var(--canvas);color:var(--canvas-ink);
  background-image:repeating-linear-gradient(0deg,rgba(58,54,46,.05) 0 1px,transparent 1px 3px),repeating-linear-gradient(90deg,rgba(255,255,255,.08) 0 1px,transparent 1px 3px)}
.cloth-in{max-width:1240px;margin:0 auto;padding:clamp(48px,7vw,88px) clamp(16px,4vw,40px) 40px;display:grid;gap:40px;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);align-items:start}
.close h2{font-size:clamp(2.2rem,5vw,3.6rem);margin-bottom:.35em}
.close p{max-width:52ch;margin:0 0 24px}
.cloth .note{transform:rotate(-1deg);color:var(--ink)}
.cloth .note h3{font:800 1.5rem/1.1 var(--display);text-transform:uppercase;margin:0 0 .5em}
.cloth .note p{margin:0}
.cloth a{color:var(--canvas-ink)}
.cloth .note a,.cloth .swatch{color:#fff}
.cloth .note a{color:var(--ink)}
.foot{grid-column:1/-1;border-top:1px solid rgba(58,54,46,.3);padding-top:24px;font-size:.95rem}
.foot p{margin:0 0 10px;max-width:none}

/* motion: one press-and-reveal per section, played from a visible default */
@keyframes paint{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0)}}
@keyframes press{from{transform:translateY(-10px) rotate(-9deg);box-shadow:0 10px 18px rgba(32,36,42,.22)}to{transform:rotate(-4deg)}}
.group.reveal .band{animation:paint .9s var(--ease) both}
.group.reveal>.tape.pin{animation:press .6s var(--ease) .45s both}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.group.reveal .band,.group.reveal>.tape.pin{animation:none}.swatch{transition:none}}

@media (max-width:1000px){.hero,.cloth-in{grid-template-columns:1fr}.note{transform:rotate(.6deg)}}
@media (max-width:820px){
  .group{grid-template-columns:1fr}
  .band-in{position:static;padding:40px 20px 30px}
  .list{border-left:0;padding:0}
  .idx-label{display:none}
}
@media (max-width:600px){.idx{display:none}.top-in{justify-content:space-between}}
@media (max-width:480px){.top img{height:28px}.who{font-size:1.3rem}}
'''

JS = r'''
const marks=new Map([...document.querySelectorAll('.idx a')].map(a=>[a.hash.slice(1),a]));
const seen=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting){for(const a of marks.values())a.removeAttribute('aria-current');marks.get(e.target.id)?.setAttribute('aria-current','true')}},{rootMargin:'-40% 0px -55% 0px'});
document.querySelectorAll('.review[id]').forEach(r=>seen.observe(r));
const show=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting){if(e.boundingClientRect.top>0)e.target.classList.add('reveal');show.unobserve(e.target)}},{rootMargin:'0px 0px 12% 0px'});
document.querySelectorAll('.group').forEach(g=>show.observe(g));
'''

PHONE_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2Z"/></svg>'

page = f'''<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Home Painters Pro Reviews: {n} Google Reviews, 5 out of 5 | Toronto Painters</title>
<meta name="description" content="Read all {n} Google reviews of Home Painters Pro, Toronto house and condo painters, word for word: condo repaints, exteriors, basements and repeat clients. Rated 5 out of 5.">
<meta name="theme-color" content="#f2f3ef">
<link rel="icon" href="logo.webp">
<link rel="preload" href="fonts/barlow-condensed-800-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/permanent-marker-400-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="star" viewBox="0 0 24 24"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6L2.5 9.4l6.6-.8z"/></symbol></svg>
<header class="top"><div class="top-in">
  <a href="{SITE}/"><img src="logo.webp" width="350" height="87" alt="Home Painters Pro"></a>
  <div class="idx" aria-hidden="true"><span class="idx-label">{n} reviews</span><ol>{marks}</ol></div>
  <a class="swatch small" href="{SITE}/quote/">Get a quote</a>
</div></header>
<main>
  <section class="hero" aria-labelledby="top-h">
    <div>
      <h1 id="top-h">Home Painters Pro reviews</h1>
      <p class="rating">{tape(f"5 out of 5 · {n} Google reviews")}{STARS}</p>
      <p class="intro">Every review on this page is a Google review of Home Painters Pro, quoted word for word from our <a href="{GOOGLE}">Google Business Profile</a>, where you can read them all. We paint condos, houses and offices in Toronto and the GTA. Chad Caglak, Co-Owner, has painted Toronto homes for more than 20 years.</p>
      <div class="actions">
        <a class="swatch" href="{SITE}/quote/">Get a painting quote</a>
        <a class="call" href="tel:{TEL}">{PHONE_SVG}Call {PHONE}</a>
        <a class="ongoogle" href="{GOOGLE}">See the reviews on Google</a>
      </div>
    </div>
    <div class="note"><span class="tape hold" aria-hidden="true"></span>{review(HERO)}</div>
  </section>
  <div class="groups">{sections}</div>
</main>
<footer class="cloth"><div class="cloth-in">
  <div class="close">
    <h2>Want your walls on this list?</h2>
    <p>Tell us about the room, the condo or the house.</p>
    <div class="actions"><a class="swatch" href="{SITE}/quote/">Get a painting quote</a><a class="call" href="tel:{TEL}">{PHONE_SVG}Call {PHONE}</a></div>
  </div>
  <div class="note"><span class="tape hold" aria-hidden="true"></span>
    <h3>Hired us? Tell people how it went</h3>
    <p>If we painted for you, a <a href="{WRITE}">Google review</a> helps the next homeowner decide. You can also review us on <a href="https://www.homestars.com/profile/3009456-home-painters-pro">HomeStars</a>.</p>
  </div>
  <div class="foot">
    <p><strong>Home Painters Pro</strong> · 108 Fort York Blvd, Toronto · <a href="tel:{TEL}">{PHONE}</a> · <a href="{SITE}/">homepainterspro.ca</a></p>
    <p>This page is published by Home Painters Pro. The reviews are copied from Google as written, including spelling; the newest is from {newest}. <a href="{SITE}/home-painters-pro-reviews/">Our reviews page on homepainterspro.ca</a> · <a href="{SITE}/services/">Services</a> · <a href="{SITE}/serving/">Areas we serve</a> · <a href="{SITE}/blogs/">Painting guides</a></p>
  </div>
</div></footer>
<script>{JS}</script>
</body>
</html>
'''
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w').write(page)
open(os.path.join(OUT, '.nojekyll'), 'w').write('')
shutil.copy(sys.argv[2], os.path.join(OUT, 'logo.webp'))
print('ok', n, 'reviews')
