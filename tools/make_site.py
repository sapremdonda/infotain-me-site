import re, html, os, sys
repo, out = sys.argv[1], sys.argv[2]
x = open(f'{repo}/app/src/main/res/values/strings.xml', encoding='utf-8').read()
def s(k):
    v = re.search(rf'<string name="{k}"[^>]*>(.*?)</string>', x, re.S).group(1)
    v = v.replace("\\'", "'").replace('\\"', '"')
    return html.unescape(v)
kt = open(f'{repo}/app/src/main/java/com/sapremdonda/infotainme/ui/legal/LegalScreen.kt').read()
def sections(name):
    block = kt[kt.index(f'{name}(\n'):]
    block = block[:block.index('),\n    ),')]
    return re.findall(r'R\.string\.(\w+) to R\.string\.(\w+)', block)
updated = "2 December 2026"
CSS = """:root{--bg:#F2F3F7;--card:#fff;--text:#1C1C1E;--muted:#55555B;--accent:#007AFF;--border:rgba(0,0,0,.06)}
@media (prefers-color-scheme:dark){:root{--bg:#000;--card:#1C1C1E;--text:#fff;--muted:#A1A1A8;--accent:#0A84FF;--border:rgba(255,255,255,.08)}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font-family:'Nunito',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;font-weight:600;line-height:1.55}
.wrap{max-width:760px;margin:0 auto;padding:28px 16px 48px}
header{display:flex;align-items:center;gap:14px;margin-bottom:8px}header img{width:52px;height:52px;border-radius:14px}
header a{color:var(--text);text-decoration:none;font-weight:800;font-size:20px}
h1{font-size:32px;font-weight:800;margin:18px 0 4px}.updated{color:var(--accent);font-weight:700;margin:0 0 10px}
.intro{color:var(--muted);margin:0 0 18px}
.card{background:var(--card);border:1px solid var(--border);border-radius:18px;padding:18px;margin:12px 0}
.card h2{font-size:19px;font-weight:800;margin:0 0 6px}.card p,.card li{color:var(--muted);margin:0}.card ol,.card ul{margin:6px 0 0;padding-left:22px}.card li{margin:4px 0}
nav{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}nav a{background:var(--card);border:1px solid var(--border);border-radius:18px;padding:8px 14px;color:var(--accent);text-decoration:none;font-weight:700}
footer{color:var(--muted);font-size:14px;margin-top:28px}"""
def page(title, body, depth=1):
    up = '../' * depth
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Infotain Me</title><link rel="icon" href="{up}icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Nunito:wght@600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="wrap">
<header><img src="{up}icon.png" alt=""><a href="{up}">Infotain Me</a></header>
{body}
<nav><a href="{up}privacy/">Privacy Policy</a><a href="{up}terms/">Terms of Service</a><a href="{up}delete-account/">Delete Your Account</a></nav>
<footer>© 2026 Donda Softworks. All rights reserved.</footer></div></body></html>"""
def legal(name, title_key, intro_key):
    cards = ''.join(f'<div class="card"><h2>{html.escape(s(t))}</h2><p>{html.escape(s(b))}</p></div>' for t, b in sections(name))
    return page(s(title_key), f'<h1>{html.escape(s(title_key))}</h1><p class="updated">Last updated: {updated}</p><p class="intro">{html.escape(s(intro_key))}</p>{cards}')
os.makedirs(f'{out}/privacy', exist_ok=True); os.makedirs(f'{out}/terms', exist_ok=True); os.makedirs(f'{out}/delete-account', exist_ok=True)
open(f'{out}/privacy/index.html','w').write(legal('PRIVACY','legal_privacy','privacy_intro'))
open(f'{out}/terms/index.html','w').write(legal('TERMS','legal_terms','terms_intro'))
delete = """<h1>Delete Your Infotain Me Account</h1>
<p class="intro">Infotain Me by Donda Softworks. You can delete your account and everything saved online yourself, straight from the app. It takes a few seconds.</p>
<div class="card"><h2>Delete it in the app</h2><ol>
<li>Open <b>Infotain Me</b> and tap <b>More</b>, then the <b>⚙ Settings</b> gear at the top.</li>
<li>Open <b>Google Account &amp; Sync</b>.</li>
<li>Tap <b>Delete My Account</b> and confirm. You may be asked to choose your Google account again to confirm it's you.</li></ol></div>
<div class="card"><h2>What is deleted</h2><ul>
<li>The copy of your data saved online: vehicles, refuels, costs, reminders, emergency card and settings.</li>
<li>Your account details: name, email address and account ID.</li>
<li>Trips you created with friends. You're removed from trips other people created, and from any invitations.</li>
<li>Your sign-in to Infotain Me with your Google account.</li></ul>
<p style="margin-top:8px">Everything is deleted straight away. Nothing is kept afterwards.</p></div>
<div class="card"><h2>What is kept</h2><ul>
<li>Town fuel prices you chose to share stay in your town's prices. They were never linked to your name or account.</li>
<li>Infotain Me Plus purchases are handled by Google Play, which keeps its own records of payments. Cancel a subscription in Google Play → Payments &amp; subscriptions.</li>
<li>The data on your phone stays until you delete the app (or clear its data), so you decide what happens to it.</li></ul></div>
<div class="card" id="some-data"><h2>Delete only some of your data</h2><p>You don't have to delete your account to remove data:</p><ul>
<li><b>One entry:</b> open any refuel, cost, reminder or handover and tap <b>Delete</b>. If you're signed in, the online copy is updated too.</li>
<li><b>A vehicle and everything logged for it:</b> Settings → your vehicle → <b>Delete</b>.</li>
<li><b>The online copy only:</b> sign out in Settings → Google Account &amp; Sync, then ask us to delete the online copy (below). Your phone keeps its data.</li>
<li><b>Town fuel prices you shared:</b> these aren't linked to you, so they can't be picked out; turn off price sharing to stop sharing more.</li></ul></div>
<div class="card"><h2>Can't open the app?</h2><p>Email Donda Softworks at the address shown on Infotain Me's Google Play page, from the email address of your account, and ask us to delete it. We'll delete your account and online data within 30 days and reply to confirm.</p></div>"""
open(f'{out}/delete-account/index.html','w').write(page('Delete Your Account', delete))
home = """<h1>Infotain Me</h1><p class="intro">Fuel, costs, reminders and help on the road for your car, bike or scooter. Made for India, in English, Hindi, Gujarati, Marathi and Tamil.</p>
<div class="card"><h2>By Donda Softworks</h2><p>Infotain Me keeps your data on your phone unless you choose to save a copy online. No ads, no tracking.</p></div>"""
open(f'{out}/index.html','w').write(page('Home', home, depth=0).replace('<title>Home · Infotain Me</title>','<title>Infotain Me</title>'))
print('ok')
