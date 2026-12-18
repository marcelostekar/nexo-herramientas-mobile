"""Arma www/ para Capacitor: pantalla principal + las 3 apps gratuitas con la capa nativa inyectada.
Uso: python -I build_www.py   (luego: npx cap sync)
"""
import pathlib, re, shutil
R = pathlib.Path(__file__).parent
D = R.parent.parent / "9-apps" / "dist"
W = R / "www"
if W.exists():
    shutil.rmtree(W)
W.mkdir()
native = (R / "src" / "native.js").read_text(encoding="utf-8")
apps = [("utm", "Constructor de enlaces UTM", "UTM link builder"),
        ("firma-email", "Generador de firma de correo", "Email signature generator"),
        ("roi-automatizacion", "Calculadora de ROI de automatización", "Automation ROI calculator"),
        ("detective-phishing", "Detective de phishing (juego)", "Phishing detective (game)")]
for slug, es, en in apps:
    h = (D / f"{slug}.html").read_text(encoding="utf-8")
    h = h.replace("</body>", "<script>" + native + "</script></body>", 1)
    h = h.replace('<header><div class="lg">', '<header><a href="index.html" style="color:#9aa8bf;text-decoration:none;margin-right:12px">&larr;</a><div class="lg">', 1)
    (W / f"{slug}.html").write_text(h, encoding="utf-8")
cards = "".join(f'<a class="c" href="{s}.html"><b data-es="{es}" data-en="{en}"></b></a>' for s, es, en in apps)
index = """<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Nexo Herramientas</title><style>
:root{--bg:#0c121c;--c:#151d33;--t:#eef1ff;--m:#9aa8bf}*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--t);font:16px/1.5 Arial,sans-serif;padding:max(20px,env(safe-area-inset-top)) 20px 30px}
.lg{display:flex;align-items:center;gap:10px;font-weight:800;letter-spacing:2px;margin-bottom:24px}.lg i{width:34px;height:34px;border-radius:9px;background:linear-gradient(135deg,#2f6bff,#7c5cff);display:grid;place-items:center;font-style:normal}
h1{font-size:26px;margin:0 0 6px}p{color:var(--m);margin:0 0 20px}.c{display:block;background:var(--c);border:1px solid #2c3a75;border-radius:14px;padding:18px;margin:12px 0;color:var(--t);text-decoration:none;font-size:18px}
small{color:var(--m);display:block;margin-top:24px}a.l{color:#8fb0ff}
</style></head><body><div class="lg"><i>N</i>NEXO</div>
<h1 id="t"></h1><p id="s"></p>__CARDS__
<small id="f"></small>
<script>
var en=(navigator.language||'es').toLowerCase().indexOf('en')===0;
document.getElementById('t').textContent=en?'Nexo Tools':'Nexo Herramientas';
document.getElementById('s').textContent=en?'Free tools that work offline. Your data stays on your device.':'Herramientas gratuitas que funcionan sin internet. Tus datos quedan en tu dispositivo.';
document.getElementById('f').innerHTML=(en?'Informational tools, not professional advice. ':'Herramientas orientativas, no reemplazan asesoramiento profesional. ')+'<a class="l" href="https://tools.nexoaudit.com/privacidad.html">'+(en?'Privacy':'Privacidad')+'</a> · nexoaudit.com';
document.querySelectorAll('b[data-es]').forEach(function(b){b.textContent=en?b.dataset.en:b.dataset.es});
</script></body></html>""".replace("__CARDS__", cards)
(W / "index.html").write_text(index, encoding="utf-8")
print(sorted(p.name for p in W.iterdir()))
