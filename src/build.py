#!/usr/bin/env python3
"""Builds the Lovelift site from the app's real plans. Run: python3 src/build.py
Plan data: src/programs.json, exported from atlas-personal packages/db/content. Every plan on the site is in the app."""
import json, html, datetime
from pathlib import Path
R = Path(__file__).resolve().parent.parent
D = json.load(open(R/'src/programs.json')); N = D['names']
P = {p['slug']: p for p in D['TOGETHER_PROGRAMS'] + D['TOGETHER_STANDALONE']}
BASE = 'https://dottti.github.io/lovelift/'
APP = 'https://apps.apple.com/app/id6793484121'
TODAY = datetime.date.today().isoformat()
e = html.escape
def store(ct): return f'{APP}?pt=129107142&ct={ct}&mt=8'

# url, program, search title, h1, meta description, opening answer, extra questions
PLANS = [
 ('couples-workout-plan','together-3day','Couples Workout Plan: 3 Days a Week, 8 Weeks (Free)','A couples workout plan for 3 days a week',
  'A free 8-week gym plan for two. Three 45-minute days, every set and rep listed, with stations you swap so nobody waits.',
  'Train three days a week, 45 minutes a day, for eight weeks. Each day opens with one lift you take in turns. After that you work in pairs of stations: one of you on each, then you switch.',
  [('What if one of us is much stronger?','Follow the same plan with your own weights. Pick a load you can control for 12 clean reps, whatever that number is for you.'),
   ('Can beginners do this plan?','Yes. It is written for beginners. It uses mostly dumbbells, cables and machines. The two barbell moves are the hip thrust and the glute bridge, and you can swap either one.')]),
 ('couples-gym-routine-4-day','together-4day','Couples Gym Routine: 4-Day Upper/Lower Split for Two','A 4-day couples gym routine',
  'A free 10-week upper/lower split for two people who already train. Four 50-minute days with every exercise, set and rep.',
  'Two upper days and two lower days a week, about 50 minutes each, for ten weeks. It suits couples who both already train.',
  [('Which days should we train?','Upper, lower, rest, upper, lower works well. Any four days are fine if you do not put the two lower days back to back.')]),
 ('glute-workout-for-couples','glute-split-together-4day','Glute and Shoulder Workout Plan for Couples: 4 Days','A glute and shoulder plan for two',
  'A free 12-week glute and shoulder split written for two people. Four days a week with stations you swap.',
  'Four days a week for twelve weeks: glutes and hamstrings, then push, then quads and glutes, then pull. Your partner spots and counts on the first lift, then you swap stations.',
  [('Will this work if only one of us wants glutes?','Yes. Two of the four days train chest, shoulders, back and arms, and every exercise can be swapped for one person in the app.')]),
 ('30-minute-partner-workout','partner-30','30-Minute Partner Workout With Dumbbells','A 30-minute partner workout',
  'A free full-body partner workout with two pairs of dumbbells. Seven moves, 30 minutes, one of you on each move.',
  'You need two pairs of dumbbells and 30 minutes. One of you takes the first move of each pair and one takes the second. Do your set, then switch.',
  [('Can we do it at home?','Yes. Two pairs of dumbbells and floor space for two people is all it needs.')]),
 ('4-day-glute-split','glute-split-4day','4-Day Glute Split: Free 12-Week Gym Plan','A 4-day glute split',
  'A free 12-week glute split. Two lower days, two upper days, every exercise with sets, reps and rest.',
  'Two lower days and two upper days a week for twelve weeks. One lower day is led by the hip thrust, the other by the squat.',
  [('Why train upper body in a glute plan?','Shoulders and back change the line from shoulders to waist to hips, so both stay in every week.')]),
 ('3-day-glute-workout-plan','glutes-first-3day','3-Day Glute Workout Plan for Beginners (Gym, 12 Weeks)','A 3-day glute plan for beginners',
  'A free beginner glute plan with no barbell squats. Two glute days and one upper day a week for 12 weeks.',
  'Two glute days and one upper day a week for twelve weeks. No day needs a barbell squat.',
  [('I have never done a hip thrust. How do I start?','Start light. Keep your chin tucked and ribs down, and pause for one second at the top of every rep.')]),
 ('glute-and-leg-workout-plan','glutes-legs-4day','Glute and Leg Workout Plan: 4 Days a Week, 10 Weeks','A glute and leg plan, 4 days a week',
  'A free 10-week lower-body plan. Three leg and glute days plus one upper day, with sets, reps and rest times.',
  'Three lower-body days and one upper day a week for ten weeks. The three lower days lead with the hip thrust, the squat and the glute bridge.',
  [('When do I add weight?','When every set reaches the top of its rep range, add weight at the next session.')]),
 ('3-day-full-body-fat-loss-workout','lean-strong-3day','3-Day Full Body Workout Plan for Fat Loss (Gym)','A 3-day full-body plan for losing fat',
  'A free 8-week full-body plan with weights and short rests. Three 40-minute days, all sets and reps listed.',
  'Three full-body days a week, about 40 minutes each, for eight weeks. You lift in back-to-back pairs with short rests.',
  [('Will this plan make me lose fat by itself?','No. Fat loss comes from eating a little less than you use. Lifting helps you keep muscle while you do it.')]),
 ('20-minute-glute-workout-at-home','glutes-20','20-Minute Glute Workout at Home, No Equipment','A 20-minute glute workout at home',
  'A free glute and leg workout with no equipment. Five moves, 20 minutes, works in a hotel room.',
  'Five bodyweight moves, 20 minutes, no equipment. Work down the list and finish all sets of one move before the next.',
  [('How often can I do it?','Two or three times a week, with a day between sessions, is a sensible start.')]),
 ('10-minute-ab-workout','quick-abs','10-Minute Ab Workout, No Equipment','A 10-minute ab workout',
  'A free 10-minute ab workout with four floor moves. Add it to the end of any session.',
  'Four moves on the floor, about 10 minutes. Add it to the end of any workout.',
  [('Will ab exercises burn belly fat?','They make the muscle stronger. They do not choose where your body loses fat.')]),
]
CHALL = ('glute-challenge','Glute Challenge: 3, 6 and 9 Month Gym Plans (Free)')
TWO = ('couples-workout-challenge','Couples Workout Challenge: 2 Weeks, 6 Workouts Each (Free)')
HOME = ('couples-workout-at-home-for-beginners','Couples Workout at Home for Beginners: 4 Weeks (Free)')
# Pages outside PLANS that every plan list links to: url, heading, line.
EXTRA = [(HOME[0],'Couples workout at home for beginners','Four weeks, three days a week, two pairs of dumbbells.'),
         (TWO[0],'Couples workout challenge: 2 weeks','Six workouts each, one shared progress bar.'),
         (CHALL[0],'Glute challenge: 3, 6 or 9 months','Pick a length and see every phase.')]

CSS = '''
:root{--forest:#234c3d;--deep:#17342a;--pist:#c9dea6;--cream:#fff8eb;--rose:#f4a7b1;--plum:#7a2440;--line:#e6dcc6}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth}
body{margin:0;background:var(--cream);color:var(--deep);font:17px/1.6 Nunito,system-ui,sans-serif;overflow-x:clip}
img{max-width:100%;height:auto;display:block}a{color:var(--forest)}
.w{max-width:1120px;margin:auto;padding:0 max(5vw,18px)}
nav{background:var(--rose)}nav .w{display:flex;gap:20px;align-items:center;padding-block:14px;flex-wrap:wrap}
nav a{color:var(--deep);font-weight:700;text-decoration:none;padding:8px 0}nav .b{display:flex;gap:10px;align-items:center;margin-right:auto;font-size:21px;font-weight:800}nav img{width:38px;border-radius:9px}
.hero{background:var(--rose);overflow:hidden}.hero .w{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center;padding-block:36px 0}
h1{font-size:clamp(34px,5.4vw,60px);line-height:1.06;font-weight:800;margin:0 0 18px;color:var(--forest);text-wrap:balance}
.hero p{font-size:20px;color:var(--plum);max-width:34em}h2{font-size:clamp(25px,3.2vw,36px);line-height:1.15;color:var(--forest);margin:0 0 14px}h3{font-size:20px;margin:0 0 6px;color:var(--forest)}
.cta{display:inline-block;background:var(--forest);color:#fff;font-weight:800;padding:15px 26px;border-radius:16px;text-decoration:none;margin:8px 0 28px}.cta:hover{background:var(--deep)}
a:focus-visible,summary:focus-visible{outline:3px solid var(--plum);outline-offset:3px}
.phones{display:flex;gap:18px;justify-content:center;height:480px}.phones img{width:min(250px,46%);height:auto;align-self:flex-start;border:7px solid var(--deep);border-radius:36px}.phones img+img{margin-top:56px}
section{padding:clamp(36px,5vw,68px) 0}.green{background:var(--forest);color:var(--cream)}.green h2,.green h3{color:var(--pist)}.pist{background:var(--pist)}
.three{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:30px}
.plans{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;padding:0;list-style:none}.plans a{display:block;height:100%;background:#fff;border-radius:18px;padding:20px;text-decoration:none;color:var(--deep)}.plans a:hover{box-shadow:0 0 0 3px var(--rose)}.plans b{display:block;color:var(--forest);font-size:19px;line-height:1.25;margin-bottom:6px}
.top{background:var(--pist);padding:32px 0 26px}.top p{font-size:19px;max-width:42em;margin:0 0 14px}.crumb{font-size:15px}
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;background:#fff;border-radius:14px;margin:12px 0 30px}caption{text-align:left;font-weight:800;font-size:21px;color:var(--forest);padding:12px 0}
th,td{text-align:left;padding:11px 14px;border-bottom:1px solid var(--line)}th{font-size:15px}tbody th{font-size:16px;font-weight:700}
.tally{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;margin:18px 0}.tally fieldset{background:#fff;border:2px solid var(--pist);border-radius:18px;padding:14px 20px;margin:0}.tally legend{font-weight:800;color:var(--forest);padding:0 6px}.tally label{display:flex;gap:12px;align-items:center;padding:9px 0;cursor:pointer}.tally input{width:24px;height:24px;accent-color:var(--forest);flex:none}
.bar{appearance:none;display:block;width:100%;height:22px;border:0;border-radius:99px;overflow:hidden;background:#fff}.bar::-webkit-progress-bar{background:#fff}.bar::-webkit-progress-value{background:var(--rose);transition:width .4s}.bar::-moz-progress-bar{background:var(--rose)}
@media(prefers-reduced-motion:reduce){.bar::-webkit-progress-value{transition:none}html{scroll-behavior:auto}}
.reset{font:inherit;font-weight:700;background:none;border:2px solid var(--forest);color:var(--forest);border-radius:12px;padding:9px 16px;cursor:pointer}.reset:focus-visible,.tally input:focus-visible{outline:3px solid var(--plum);outline-offset:3px}
details{border-bottom:1px solid var(--line);padding:14px 0}summary{font-weight:800;cursor:pointer}
footer{background:var(--deep);color:var(--cream);padding:34px 0}footer a{color:var(--pist);margin-right:18px;display:inline-block;padding:6px 0}
@media(max-width:760px){.hero .w{grid-template-columns:1fr}.phones{height:360px}th,td{padding:9px 7px;font-size:15px}}
'''
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('</','<\\/')+'</script>'
def page(path, title, desc, body, lds=(), ct='site', index=True):
    up = '../' if path else ''
    out = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{path+'/' if path else ''}">{'' if index else '<meta name="robots" content="noindex">'}
<meta name="apple-itunes-app" content="app-id=6793484121"><meta name="theme-color" content="#f4a7b1">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{BASE}{path+'/' if path else ''}"><meta property="og:image" content="{BASE}img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}img/icon.png"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;700;800&display=swap" rel="stylesheet"><link rel="stylesheet" href="{up}style.css">
{''.join(ld(x) for x in lds)}</head><body>
<nav><div class="w"><a class="b" href="{up or './'}"><img src="{up}img/icon.png" alt="" width="38" height="38">Lovelift</a><a href="{up}#plans">Free plans</a><a href="{store(ct)}">Get the app</a></div></nav>
<main>{body}</main>
<footer><div class="w"><p>Lovelift is a free gym tracker for couples, on iPhone. Stop any exercise that causes pain, and ask a doctor first if you have an injury or a health condition.</p>
<a href="{store(ct)}">App Store</a><a href="{up}couples-workout-plan/">Couples workout plan</a><a href="{up}join/">Join your partner</a><a href="https://atlas-production-8c18.up.railway.app/privacy">Privacy</a><a href="https://atlas-production-8c18.up.railway.app/support">Support</a></div></footer>
</body></html>'''
    d = R/path; d.mkdir(parents=True, exist_ok=True); (d/'index.html').write_text(out)

def reps(x):
    if 'secMin' in x: return f"{x['secMin']} to {x['secMax']} sec"
    return f"{x['repsMin']} to {x['repsMax']}" if x['repsMin'] != x['repsMax'] else str(x['repsMin'])
def table(title, xs):
    rows, seen = '', {}
    for x in xs:
        g = x.get('superset'); tag = ''
        if g: seen[g] = seen.get(g, 0)+1; tag = f"{g}{'AB'[seen[g]-1]}. "
        rows += f"<tr><th scope=\"row\">{tag}{e(N[x['ex']])}</th><td>{x['sets']}</td><td>{reps(x)}</td><td>{x['restS']} sec</td></tr>"
    return f'<div class="scroll"><table><caption>{e(title)}</caption><thead><tr><th scope="col">Exercise</th><th scope="col">Sets</th><th scope="col">Reps</th><th scope="col">Rest</th></tr></thead><tbody>{rows}</tbody></table></div>'
clean = lambda s: s.replace(' — ', ': ').replace('Together: ', '')
def faq_ld(qs): return {'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in qs]}
def crumb(path, name): return {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Lovelift','item':BASE},{'@type':'ListItem','position':2,'name':name,'item':f'{BASE}{path}/'}]}
def faqs(qs): return ''.join(f'<details open><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in qs)
def others(path): 
    return '<section class="pist"><div class="w"><h2>More free plans</h2><ul class="plans">'+''.join(f'<li><a href="../{u}/"><b>{e(h)}</b>{e(d)}</a></li>' for u,_,_,h,d,_,_ in PLANS if u!=path)+''.join(f'<li><a href="../{u}/"><b>{e(h)}</b>{e(d)}</a></li>' for u,h,d in EXTRA if u!=path)+'</ul></div></section>'
def appcta(ct, two): 
    t = 'Log this plan together' if two else 'Log this plan in Lovelift'
    b = 'Lovelift has this plan ready to start. You each log your own weights, and you can see each other’s sets.' if two else 'Lovelift has this plan ready to start. Tap a weight, tap the reps, and the rest timer runs itself.'
    return f'<section class="green"><div class="w"><h2>{t}</h2><p>{b} It is free on iPhone.</p><a class="cta" style="background:var(--pist);color:var(--deep)" href="{store(ct)}">Get Lovelift free</a></div></section>'

for path, slug, title, h1, desc, lead, qs in PLANS:
    p = P[slug]; two = 'couple' in p['tags'].get('setting', [])
    if 'workouts' in p:
        days = ''.join(table(f"Day {i}: {clean(w['title'])} ({w['estDurationMin']} min)", w['exercises']) for i,w in enumerate(p['workouts'],1))
        weeks = '<h2>What to change each week</h2><ul>'+''.join(f'<li><b>Week {k}.</b> {e(v)}</li>' for k,v in p['weekNotes'].items())+'</ul>'
    else: days, weeks = table('The workout', p['exercises']), ''
    allx = [x for w in p.get('workouts',[p]) for x in w['exercises']]
    how = ('<p>Moves with the same number are a pair. One of you does A while the other does B, then you switch.</p>' if two else
           '<p>Moves with the same number are a pair. Do A, then B, then rest.</p>') if any('superset' in x for x in allx) else ''
    body = f'<div class="top"><div class="w"><p class="crumb"><a href="../">Lovelift</a> / Free plans</p><h1>{e(h1)}</h1><p>{e(lead)}</p></div></div><section><div class="w"><h2>The full plan</h2>{how}{days}{weeks}</div></section>{appcta(path[:30],two)}<section><div class="w"><h2>Questions</h2>{faqs(qs)}</div></section>{others(path)}'
    page(path, title, desc, body, [faq_ld(qs), crumb(path,h1)], path[:30])

# Two-week couples challenge. Same three days as the app's together-3day plan, plus partner-30 as the home swap.
# The tally is saved on the visitor's own device (localStorage) and is never sent anywhere.
tp = P['together-3day']; home30 = P['partner-30']
days = [clean(w['title']) for w in tp['workouts']]
sched = ''.join(f'<tr><th scope="row">Week {wk}, {d}</th><td>{e(days[i])}</td><td>{note}</td></tr>' for wk,note in ((1,'Learn the moves. Leave two reps in reserve.'),(2,'Same weights. Try for one more rep per set.')) for i,d in enumerate(('Monday','Wednesday','Friday')))
def person(k, name): return f'<fieldset><legend>{name}</legend>'+''.join(f'<label><input type="checkbox" data-k="{k}{i}">Week {i//3+1}, workout {i%3+1}</label>' for i in range(6))+'</fieldset>'
qs=[('Can beginners do this challenge?','Yes. The three workouts come from a beginner plan and use mostly dumbbells, cables and machines. You can swap the barbell hip thrust and glute bridge for dumbbell versions.'),
 ('What if one of us is much stronger?','You each use your own weights. The score counts finished workouts, so the stronger one gets no head start.'),
 ('What if we miss a day?','Move it to any other day that week. Leave a rest day between workouts when you can.'),
 ('Can we do it at home?','Yes. Replace any day with the 30-minute dumbbell workout on this page. You need two pairs of dumbbells.'),
 ('What do we do after two weeks?','The same three days run for eight weeks in our 3-day couples workout plan. Keep your weights and carry on.')]
body = f"""<div class="top"><div class="w"><p class="crumb"><a href="../">Lovelift</a> / Free plans</p><h1>A two-week couples workout challenge</h1><p>You each finish six workouts in two weeks, three a week. Every finished workout fills the same bar, so you win together at twelve.</p><p>Start on Monday 1 February 2027 and the two weeks end on Valentine’s Day.</p></div></div>
<section><div class="w"><h2>The rules</h2><ul><li>Three workouts a week each, about 45 minutes.</li><li>Use your own weights. Only finished workouts count.</li><li>Train together when you can. Training apart counts too.</li><li>Choose a reward together before you start. Finish all twelve to earn it.</li></ul>
<div class="scroll"><table><caption>Your two weeks</caption><thead><tr><th scope="col">Day</th><th scope="col">Workout</th><th scope="col">Goal</th></tr></thead><tbody>{sched}</tbody></table></div></div></section>
<section class="pist"><div class="w"><h2 id="score">Your shared score</h2><p id="tally-text" role="status">0 of 12 workouts done</p><progress class="bar" id="bar" max="12" value="0" aria-labelledby="score"></progress>
<div class="tally">{person('a','You')}{person('b','Your partner')}</div><p>Ticks are saved on this device only.</p><button class="reset" type="button" id="reset">Clear all ticks</button></div></section>
<section><div class="w"><h2>The three workouts</h2><p>Moves with the same number are a pair. One of you does A while the other does B, then you switch.</p>{''.join(table(f"Workout {i}: {clean(w['title'])} ({w['estDurationMin']} min)", w['exercises']) for i,w in enumerate(tp['workouts'],1))}
<h2>The home swap</h2><p>No gym that day? Do this one instead. It counts the same.</p>{table('30-minute partner workout with dumbbells', home30['exercises'])}</div></section>
<section class="green"><div class="w"><h2>Log the workouts together</h2><p>These workouts are in Lovelift, ready to start. You each log your own weights and see each other’s sets. It is free on iPhone.</p><a class="cta" style="background:var(--pist);color:var(--deep)" href="{store(TWO[0])}">Get Lovelift free</a></div></section>
<section><div class="w"><h2>Questions</h2>{faqs(qs)}<p><a href="../couples-workout-plan/">See the 8-week couples workout plan</a></p></div></section>{others(TWO[0])}
<script>(function(){{var K='lovelift-2week',b=[].slice.call(document.querySelectorAll('.tally input')),s={{}};try{{s=JSON.parse(localStorage.getItem(K))||{{}}}}catch(x){{}}
function show(){{var n=b.filter(function(i){{return i.checked}}).length;document.getElementById('bar').value=n;document.getElementById('tally-text').textContent=n===12?'12 of 12 workouts done. You both finished!':n+' of 12 workouts done'}}
function save(){{var o={{}};b.forEach(function(i){{if(i.checked)o[i.dataset.k]=1}});try{{localStorage.setItem(K,JSON.stringify(o))}}catch(x){{}}show()}}
b.forEach(function(i){{i.checked=!!s[i.dataset.k];i.addEventListener('change',save)}});document.getElementById('reset').addEventListener('click',function(){{b.forEach(function(i){{i.checked=false}});save()}});show()}})()</script>"""
page(TWO[0], TWO[1], 'A free 2-week couples workout challenge for beginners. Six workouts each, every set and rep listed, and a shared progress bar to fill together.', body, [faq_ld(qs), crumb(TWO[0],'Couples workout challenge')], TWO[0][:30])

# Four-week beginner plan for two at home, made of three workouts that are in the app: partner-30, glutes-20, quick-abs.
g20 = P['glutes-20']; abs10 = P['quick-abs']
wk = [('1','Do one set fewer of each move. Swap jump squats for plain squats. Stop each set while you could still do three more reps.'),
 ('2','Do every set in the tables. Keep the same dumbbells.'),
 ('3','Same weights. Add one or two reps per set until you reach the top number.'),
 ('4','If a move hits the top number on every set, pick a heavier pair. No heavier pair? Take three seconds to lower each rep.')]
qs=[('Do we need any equipment?','Two pairs of dumbbells for Monday and Friday, one for each of you. Wednesday needs nothing but floor space.'),
 ('What if we only have one pair of dumbbells?','Take turns. One of you does the set while the other rests. Monday and Friday then take longer than 30 minutes.'),
 ('What if we can\u2019t do a push-up yet?','Put your hands on a sofa or a sturdy table. Move to the floor when you can do 15 that way.'),
 ('What if one of us is stronger?','Use different dumbbells and the same plan. The stronger one can slow each rep down if the weights feel light.'),
 ('What do we do after four weeks?','Run the plan again with heavier dumbbells, or take the 3-day couples workout plan to a gym.')]
sched = ''.join(f'<tr><th scope="row">{d}</th><td>{w}</td><td>{m}</td></tr>' for d,w,m in (('Monday','Partner dumbbell workout','30 min'),('Wednesday','Legs and glutes, then abs','30 min'),('Friday','Partner dumbbell workout','30 min')))
body = f"""<div class="top"><div class="w"><p class="crumb"><a href="../">Lovelift</a> / Free plans</p><h1>A couples workout at home for beginners</h1><p>Train together three days a week, 30 minutes a day, for four weeks. You need two pairs of dumbbells and floor space for two.</p></div></div>
<section><div class="w"><h2>Your week</h2><div class="scroll"><table><caption>The same three days, every week</caption><thead><tr><th scope="col">Day</th><th scope="col">Workout</th><th scope="col">Time</th></tr></thead><tbody>{sched}</tbody></table></div><p>Any three days work. Leave a rest day between them when you can. Before each workout, march on the spot and do ten slow squats with no weight.</p>
<h2>Monday and Friday</h2><p>Moves with the same number are a pair. One of you does A while the other does B, then you switch. Do the plank side by side.</p>{table('Partner dumbbell workout (30 min)', home30['exercises'])}
<h2>Wednesday</h2><p>No dumbbells today. Start together and go at your own pace.</p>{table('Legs and glutes (20 min)', g20['exercises'])}{table('Abs (10 min)', abs10['exercises'])}
<h2>What to change each week</h2><ul>{''.join(f'<li><b>Week {k}.</b> {v}</li>' for k,v in wk)}</ul></div></section>
<section class="green"><div class="w"><h2>Log it together</h2><p>All three workouts are in Lovelift. You each log your own sets and see each other\u2019s. It is free on iPhone.</p><a class="cta" style="background:var(--pist);color:var(--deep)" href="{store('home-beginners')}">Get Lovelift free</a></div></section>
<section><div class="w"><h2>Questions</h2>{faqs(qs)}<p><a href="../couples-workout-plan/">See the 3-day couples workout plan for the gym</a></p></div></section>{others(HOME[0])}"""
page(HOME[0], HOME[1], 'A free 4-week couples workout at home for beginners. Three 30-minute days, every set and rep listed, with two pairs of dumbbells.', body, [faq_ld(qs), crumb(HOME[0],'Couples workout at home for beginners')], 'home-beginners')

# Challenge page: the longest plan holds all three phases in order.
nine = P['glute-challenge-9m']; ws = nine['workouts']; body = ''
for i,(nm,why) in enumerate([('Build, weeks 1 to 12','Learn the lifts and add reps, then weight.'),('Grow, weeks 13 to 24','Heavier lead lifts.'),('Sculpt, weeks 25 to 36','Single-leg work and shorter rests.')]):
    body += f'<h2>{nm}</h2><p>{why}</p>'+''.join(table(f"Day {j}: {clean(w['title'])} ({w['estDurationMin']} min)", w['exercises']) for j,w in enumerate(ws[i*4:i*4+4],1))
qs=[('How long should I pick?','Start with 3 months. It is the Build phase on its own. The 6-month plan adds Grow, and the 9-month plan adds Sculpt.'),('What should I measure?','Waist, hips and your hip thrust weight. Log them in week 1, then at each milestone.')]
page(CHALL[0], CHALL[1], 'A free glute challenge for the gym. Pick 3, 6 or 9 months, four days a week, with every exercise, set and rep.',
 f'<div class="top"><div class="w"><p class="crumb"><a href="../">Lovelift</a> / Free plans</p><h1>Glute challenge: 3, 6 or 9 months</h1><p>Four gym days a week. Three months is one phase, six months is two, and nine months is all three.</p></div></div><section><div class="w">{body}</div></section>{appcta("glute-challenge",False)}<section><div class="w"><h2>Questions</h2>{faqs(qs)}</div></section>{others(CHALL[0])}',[faq_ld(qs),crumb(CHALL[0],'Glute challenge')],CHALL[0])

# Invite landing page, opened from the app's share message.
page('join','Join your partner on Lovelift','Your partner sent you a Lovelift code. Install the free app and type the code to link.',
 f'<div class="top"><div class="w"><h1>Your partner wants to train with you</h1><p>Linking takes about a minute. You need the code from their message. It works once, for two days.</p><a class="cta" href="{store("invite")}">1. Get Lovelift free</a></div></div><section><div class="w"><h2>Then link up</h2><ol><li>Open Lovelift and make your account.</li><li>Tap Together.</li><li>Type the code from the message and join.</li></ol><p>Your partner will see your name, photo, program and logged sets. Your body weight, measurements and notes stay private. You can unlink at any time.</p></div></section>',(),'invite',False)

HQ=[('Is Lovelift free?','Yes. There is no subscription and no advertising. Gear suggestions use affiliate links, and you can switch them off in Settings.'),
 ('Can I use it alone?','Yes. Everything except the Together tab works for one person.'),
 ('What can my partner see?','Your name, photo, program, next workout and logged sets. Body weight, measurements and notes stay private.'),
 ('Do we have to follow the same plan?','No. Each of you can run a different plan and still see each other’s week. There are also plans written for two.'),
 ('Is there an Android version?','Not today. Lovelift is on iPhone.')]
plans=''.join(f'<li><a href="{u}/"><b>{e(h)}</b>{e(d)}</a></li>' for u,_,_,h,d,_,_ in PLANS)+''.join(f'<li><a href="{u}/"><b>{e(h)}</b>{e(d)}</a></li>' for u,h,d in EXTRA)
page('', 'Lovelift: Free Couples Gym Tracker and Workout Plans','A free iPhone gym tracker for couples. Log your sets, see your partner’s week beside yours, and follow workout plans written for two.',
 f'''<div class="hero"><div class="w"><div><h1>The gym tracker you share with one person</h1><p>Log your sets. See your partner’s week beside yours. When they start a workout, join it with one tap.</p><a class="cta" href="{store('home')}">Get Lovelift free on iPhone</a></div><div class="phones"><img src="img/03-together.jpg" width="600" height="1304" alt="The Together screen: Sam is training now, a Join Sam's workout button, and both weeks side by side"><img src="img/02-log.jpg" width="600" height="1304" alt="The workout screen, where you log each set"></div></div></div>
<section><div class="w"><h2>Two workouts, one boss fight</h2><p>Train at the same time and you share one boss. Its health is every set in your workout plus every set in your partner’s. Each set either of you logs takes one off. Finish them all and the boss is beaten.</p><p>You see your partner’s last set on your own screen, and you can send a cheer like “Nice set”.</p></div></section>
<section class="green"><div class="w three"><div><h2>Link with a code</h2><p>One of you shares a short code, the other types it. That is the whole setup.</p></div><div><h2>Train at your own weight</h2><p>Follow the same plan or two different ones. You each keep your own numbers on your own phone.</p></div><div><h2>Keep private things private</h2><p>Your partner sees your workouts. Body weight, measurements and notes are yours alone.</p></div></div></section>
<section class="pist" id="plans"><div class="w"><h2>Free workout plans</h2><p>Every set and rep is on the page. No email needed.</p><ul class="plans">{plans}</ul></div></section>
<section><div class="w"><h2>Questions</h2>{faqs(HQ)}</div></section>''',
 [{'@context':'https://schema.org','@type':'MobileApplication','name':'Lovelift: Couples Gym Tracker','operatingSystem':'iOS','applicationCategory':'HealthApplication','url':BASE,'installUrl':APP,'offers':{'@type':'Offer','price':'0','priceCurrency':'USD'}},faq_ld(HQ)],'home')
(R/'style.css').write_text(CSS.strip())
urls=['']+[p[0]+'/' for p in PLANS]+[u+'/' for u,_,_ in EXTRA]
(R/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>' for u in urls)+'</urlset>')
(R/'llms.txt').write_text('# Lovelift\n\n> A free iPhone gym tracker for couples. Two linked partners log their own sets and share one boss fight when they train at the same time, and see each other\'s program, next workout and finished sets. It also works for one person.\n\n- App Store: '+APP+'\n- Price: free, no subscription, no ads\n- Platform: iPhone only\n\n## Free workout plans (full sets and reps)\n\n'+'\n'.join(f'- [{h}]({BASE}{u}/): {d}' for u,_,_,h,d,_,_ in PLANS)+''.join(f'\n- [{h}]({BASE}{u}/): {d}' for u,h,d in EXTRA)+'\n')
(R/'.nojekyll').write_text('')
print(len(urls)+1,'pages')
