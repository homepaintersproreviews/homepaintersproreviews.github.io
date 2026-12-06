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
  ['Matthew Lymer', 'Amoy Warren', 'France Lebel', 'A R', 'Lisa de Nikolits', 'Chris Spyropoulos', 'Saead S', 'Rekha Mehta', 'Lara Ghrawy', "Russ D'Abreu", 'Mohsen Keshtkar']),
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
assert sorted(n for g in GROUPS for n in g[4]) == sorted(R), 'every review exactly once'

CONTRIB = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'contrib.json')))
assert sorted(CONTRIB) == sorted(R), 'a profile link per reviewer'
e = lambda s: html.escape(s, quote=True)
month = lambda d: datetime.strptime(d, '%Y-%m-%d').strftime('%B %Y')

def card(name):
    d, text = R[name]
    body = ''.join(f'<p>{e(p).replace(chr(10), "<br>")}</p>' for p in text.split('\n\n')) if text else '<p class="none">Rated 5 stars, no written review.</p>'
    return (f'<article class="review"><header><a class="who" href="https://www.google.com/maps/contrib/{CONTRIB[name]}/reviews" rel="nofollow noopener" title="{e(name)} on Google Maps">{e(name)}</a>'
            f'<span class="stars" aria-label="5 out of 5 stars">★★★★★</span></header>'
            f'<div class="text">{body}</div>'
            f'<footer><time datetime="{d}">{month(d)}</time> · Google review</footer></article>')

sections = ''
for gid, title, lead, links, names in GROUPS:
    lk = ' · '.join(f'<a href="{SITE}{u}">{e(t)}</a>' for t, u in links)
    sections += (f'<section id="{gid}"><h2>{e(title)}</h2><p class="lead">{e(lead)}</p>'
                 + ''.join(card(n) for n in names)
                 + f'<p class="more">{lk}</p></section>')

n = len(R)
page = f'''<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Home Painters Pro Reviews: {n} Google Reviews, 5 out of 5 | Toronto Painters</title>
<meta name="description" content="Read all {n} Google reviews of Home Painters Pro, Toronto house and condo painters, word for word: condo repaints, exteriors, basements and repeat clients. Rated 5 out of 5.">
<link rel="icon" href="logo.webp">
<style>
:root {{ --ink:#1d2433; --muted:#5b6475; --line:#e3e6ec; --accent:#1f6feb; --bg:#f7f8fa; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; color:var(--ink); background:var(--bg); }}
a {{ color:var(--accent); }}
.wrap {{ max-width:860px; margin:0 auto; padding:0 20px; }}
.top {{ background:#fff; border-bottom:1px solid var(--line); }}
.top .wrap {{ display:flex; align-items:center; justify-content:space-between; gap:12px; padding:14px 20px; flex-wrap:wrap; }}
.top img {{ height:40px; width:auto; display:block; }}
.cta {{ display:inline-block; background:var(--accent); color:#fff; text-decoration:none; padding:10px 16px; border-radius:8px; font-weight:600; }}
.cta.ghost {{ background:#fff; color:var(--accent); border:1px solid var(--accent); }}
h1 {{ font-size:clamp(1.6rem,4vw,2.2rem); line-height:1.2; margin:36px 0 8px; }}
.score {{ font-size:1.1rem; margin:0 0 6px; }}
.score .stars {{ color:#e3a008; letter-spacing:2px; }}
.intro {{ color:var(--muted); margin:0 0 18px; }}
.actions {{ display:flex; gap:10px; flex-wrap:wrap; margin:0 0 10px; }}
nav.jump {{ display:flex; gap:8px; flex-wrap:wrap; margin:18px 0 8px; }}
nav.jump a {{ font-size:.9rem; padding:4px 10px; border:1px solid var(--line); border-radius:999px; background:#fff; text-decoration:none; }}
h2 {{ font-size:1.35rem; margin:40px 0 4px; }}
.lead {{ color:var(--muted); margin:0 0 14px; }}
.review {{ background:#fff; border:1px solid var(--line); border-radius:12px; padding:16px 18px; margin:0 0 12px; }}
.review header {{ display:flex; justify-content:space-between; gap:10px; font-weight:600; }}
.review .who {{ color:var(--ink); text-decoration:none; }}
.review .who:hover {{ color:var(--accent); text-decoration:underline; }}
.review .stars {{ color:#e3a008; letter-spacing:2px; font-weight:400; }}
.review .text p {{ margin:.5em 0; }}
.review .none {{ color:var(--muted); font-style:italic; }}
.review footer {{ color:var(--muted); font-size:.85rem; }}
.more {{ font-size:.95rem; }}
.foot {{ margin:48px 0 0; padding:24px 0 40px; border-top:1px solid var(--line); color:var(--muted); font-size:.9rem; }}
</style>
</head>
<body>
<div class="top"><div class="wrap">
  <a href="{SITE}/"><img src="logo.webp" width="350" height="87" alt="Home Painters Pro"></a>
  <a class="cta" href="tel:{TEL}">Call {PHONE}</a>
</div></div>
<main class="wrap">
  <h1>Home Painters Pro reviews</h1>
  <p class="score"><span class="stars" aria-hidden="true">★★★★★</span> <strong>5 out of 5</strong> from {n} Google reviews</p>
  <p class="intro">Every review on this page is a Google review of Home Painters Pro, quoted word for word from our <a href="{GOOGLE}">Google Business Profile</a>, where you can read them all. We paint condos, houses and offices in Toronto and the GTA. Chad Caglak, Co-Owner, has painted Toronto homes for more than 20 years.</p>
  <div class="actions">
    <a class="cta" href="{SITE}/quote/">Get a painting quote</a>
    <a class="cta ghost" href="{GOOGLE}">See the reviews on Google</a>
  </div>
  <nav class="jump" aria-label="Review groups">
    <a href="#condo">Condos</a><a href="#house">Houses and exteriors</a><a href="#repeat">Repeat clients</a><a href="#more">More reviews</a>
  </nav>
  {sections}
  <section>
    <h2>Hired us? Tell people how it went</h2>
    <p>If we painted for you, a <a href="{WRITE}">Google review</a> helps the next homeowner decide. You can also review us on <a href="https://www.homestars.com/profile/3009456-home-painters-pro">HomeStars</a>.</p>
  </section>
  <div class="foot">
    <p><strong>Home Painters Pro</strong> · 108 Fort York Blvd, Toronto · <a href="tel:{TEL}">{PHONE}</a> · <a href="{SITE}/">homepainterspro.ca</a></p>
    <p>This page is published by Home Painters Pro. The reviews are copied from Google as written, including spelling; the newest is from {month(max(d for d, _ in R.values()))}. <a href="{SITE}/home-painters-pro-reviews/">Our reviews page on homepainterspro.ca</a> · <a href="{SITE}/services/">Services</a> · <a href="{SITE}/serving/">Areas we serve</a> · <a href="{SITE}/blogs/">Painting guides</a></p>
  </div>
</main>
</body>
</html>
'''
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'index.html'), 'w').write(page)
open(os.path.join(OUT, '.nojekyll'), 'w').write('')
shutil.copy(sys.argv[2], os.path.join(OUT, 'logo.webp'))
print('ok', n, 'reviews')
