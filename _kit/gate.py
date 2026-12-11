#!/usr/bin/env python3
"""Accès au guide par e-mail (Africa 100 / Reggae 100).
Les 5 premières pages restent visibles ; les autres et le téléchargement se débloquent
avec le lien de l'e-mail de confirmation Kit (?acces=CODE), mémorisé sur l'appareil.
Idempotent (marqueurs CVGATE). À relancer après africa100_page.py / reggae100_page.py et shop.py."""
import os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/..")

CODE = "cv7k2"           # lien d'accès : africa100.html?acces=cv7k2
FREE = 5                 # pages visibles sans inscription
KIT_FORM = "10320023"

def b(fr, en): return f'<span data-l="fr">{fr}</span><span data-l="en">{en}</span>'

HEAD = ("<!--CVGATE--><script>(function(){try{var q=new URLSearchParams(location.search);"
 f"if(q.get('acces')==='{CODE}'){{localStorage.setItem('cv_guide','1');document.documentElement.classList.add('cvnew');q.delete('acces');"
 "history.replaceState(null,'',location.pathname+(q.toString()?'?'+q:'')+location.hash)}"
 "if(localStorage.getItem('cv_guide')==='1')document.documentElement.classList.add('cvok')}catch(e){}})()</script>"
 "<style>html:not(.cvok) .xread .xp:nth-of-type(n+" + str(FREE + 1) + "){display:none!important}"
 "html:not(.cvok) .xdlb,html:not(.cvok) .xdl{display:none!important}html.cvok .cvgate{display:none}"
 ".cvgate{background:#1c4630;color:#f3e6c8;border:3px solid #e3a21a;border-radius:20px;padding:22px 20px;margin:10px 0 26px;font:500 16px/1.5 Poppins,sans-serif;text-align:center}"
 ".cvgate .k{color:#e3a21a;font-weight:800;letter-spacing:.14em;text-transform:uppercase;font-size:12px}"
 ".cvgate h3{font:800 clamp(21px,5vw,27px)/1.2 Poppins,sans-serif;margin:6px 0 8px;color:#f3e6c8}.cvgate p{margin:0 0 14px}"
 ".cvgate form{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;max-width:520px;margin:0 auto}"
 ".cvgate input{flex:1 1 220px;min-width:0;font:500 16px Poppins,sans-serif;padding:12px 16px;border-radius:999px;border:2px solid #e3a21a;background:#f3e6c8;color:#14301f}"
 ".cvgate button{font:800 16px Poppins,sans-serif;background:#e3a21a;color:#14301f;border:0;border-radius:999px;padding:12px 20px;cursor:pointer}"
 ".cvwel{display:none}html.cvnew .cvwel{display:block;position:fixed;z-index:9999;left:12px;right:12px;top:12px;max-width:560px;margin:0 auto;background:#1c4630;color:#f3e6c8;border:3px solid #e3a21a;border-radius:18px;padding:16px 44px 16px 18px;font:500 15px/1.45 Poppins,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.35);animation:cvin .45s ease-out}"
 "@keyframes cvin{from{transform:translateY(-30px);opacity:0}to{transform:none;opacity:1}}"
 ".cvwel b{display:block;font:800 19px/1.25 Poppins,sans-serif;color:#e3a21a;margin-bottom:4px}.cvwel a{color:#e3a21a;font-weight:700}"
 ".cvwel button{position:absolute;top:8px;right:10px;background:none;border:0;color:#f3e6c8;font-size:24px;line-height:1;cursor:pointer}"
 ".cvgate small{display:block;margin-top:10px;font-size:12px;color:#cfc3a5}.cvgate .ok{display:none;font-weight:700;color:#e3a21a;margin-top:4px}</style><!--/CVGATE-->")

def welcome(g, total):
    return ('<!--CVGATE--><div class="cvwel" role="status"><button type="button" aria-label="Fermer / Close" onclick="this.parentNode.remove()">×</button>'
     '<b>✅ ' + b("Inscription confirmée !", "Subscription confirmed!") + '</b>'
     + b(f"Bienvenue. Les {total} pages du guide sont débloquées sur cet appareil. <a href=\"#guide-top\">Commencer la lecture</a>",
         f"Welcome. All {total} pages of the guide are now unlocked on this device. <a href=\"#guide-top\">Start reading</a>")
     + "<script>(function(){var w=document.currentScript.parentNode;if(!document.documentElement.classList.contains('cvnew'))return;"
     f"try{{var c=function(){{if(window.goatcounter&&goatcounter.count)goatcounter.count({{path:'confirmation-email-{g}',title:'E-mail confirmé ({g})',event:true}})}};setTimeout(c,1500)}}catch(x){{}}"
     "w.querySelector('a').onclick=function(){w.remove()}})()</script></div><!--/CVGATE-->")

def gate_box(g, total):
    rest = total - FREE
    return ('<!--CVGATE--><div class="cvgate" id="debloquer"><div class="k">🔓 ' + b("Suite du guide", "Rest of the guide") + '</div>'
     '<h3>' + b(f"Débloque les {rest} autres pages", f"Unlock the other {rest} pages") + '</h3>'
     '<p>' + b("Laisse ton e-mail : tu reçois tout de suite le lien d’accès au guide complet, à lire ici ou à télécharger.",
               "Leave your email: you’ll instantly get the link to the full guide, to read here or download.") + '</p>'
     f'<form action="https://app.kit.com/forms/{KIT_FORM}/subscriptions" method="post">'
     '<input type="email" name="email_address" required autocomplete="email" placeholder="email@exemple.com" aria-label="E-mail">'
     '<button type="submit">' + b("Recevoir le guide", "Get the guide") + '</button></form>'
     '<p class="ok">' + b("C’est envoyé ! Ouvre l’e-mail de cheetah vinyl et clique sur le bouton pour débloquer le guide. (Pense à regarder dans les spams.)",
                         "Sent! Open the email from cheetah vinyl and tap the button to unlock the guide. (Check your spam folder too.)") + '</p>'
     '<small>' + b("Gratuit. Pas de spam. Désinscription en un clic.", "Free. No spam. Unsubscribe in one click.") + '</small>'
     "<script>(function(){var w=document.currentScript.parentNode,f=w.querySelector('form'),ok=w.querySelector('.ok');"
     "f.addEventListener('submit',function(e){e.preventDefault();var bt=f.querySelector('button');bt.disabled=true;"
     f"try{{if(window.goatcounter&&goatcounter.count)goatcounter.count({{path:'inscription-email-{g}-page',title:'Inscription e-mail ({g}, page guide)',event:true}})}}catch(x){{}}"
     "fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}}).then(function(r){return r.json()}).then(function(j){"
     "if(j&&j.status==='success'){f.style.display='none';ok.style.display='block'}"
     "else{bt.disabled=false;var i=f.querySelector('input');i.setCustomValidity(document.documentElement.lang==='en'?'Please check your email address':'Vérifie ton adresse e-mail');i.reportValidity();i.oninput=function(){i.setCustomValidity('')}}})"
     ".catch(function(){f.submit()})})})()</script></div><!--/CVGATE-->")

for f, g in (("africa100.html", "africa100"), ("reggae100.html", "reggae100")):
    t = open(f, encoding="utf-8").read()
    t = re.sub(r"<!--CVGATE-->.*?<!--/CVGATE-->", "", t, flags=re.S)
    t = t.replace(b("<b>Sans inscription</b>, sans paiement", "<b>No sign-up</b>, no payment"),
                  b("<b>Gratuit</b>, reçu par e-mail", "<b>Free</b>, sent by email"))
    t = t.replace("</head>", HEAD + "</head>", 1)
    figs = [m.end() for m in re.finditer(r'<figure class="xp">.*?</figure>', t, flags=re.S)]
    assert len(figs) > FREE, f
    k = figs[FREE - 1]
    t = t[:k] + gate_box(g, len(figs)) + t[k:]
    first = re.search(r'<figure class="xp">', t).start()
    t = t[:first] + '<!--CVGATE--><span id="guide-top"></span><!--/CVGATE-->' + t[first:]
    t = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + welcome(g, len(figs)), t, count=1)
    open(f, "w", encoding="utf-8").write(t)
    print(f, "pages:", len(figs), "gate after", FREE)
