"""Trilingual page (EN default, PT, ES), request-stamp UI."""
PAGE = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1518 — LGPD Request Builder</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,sans-serif;background:radial-gradient(900px 520px at 8% -10%,#2dd4bf33,transparent),radial-gradient(800px 500px at 112% 112%,#2dd4bf22,transparent),#0a0f14;color:#eef6f2}
.wrap{max-width:1160px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.15);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#dbe7e1;font-weight:700;cursor:pointer}
.pill button.on{background:#2dd4bf;color:#0a1408}
h1{font-size:clamp(30px,5vw,54px);margin:20px 0 6px;line-height:1.05}.sub{color:#b9cdc4;max-width:760px;line-height:1.55;font-size:18px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:16px;margin-top:18px}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.13);border-radius:26px;padding:22px;backdrop-filter:blur(14px);min-width:0}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(150px,100%),1fr));gap:12px}
.stat{background:rgba(255,255,255,.06);border:1px solid #2dd4bf55;border-radius:20px;padding:16px;min-width:0}
.stat span{display:block;color:#a9bfb4;font-size:13px;overflow-wrap:anywhere}.stat b{font-size:clamp(24px,4vw,38px);display:block;margin-top:6px;color:#2dd4bf;overflow-wrap:anywhere}
.hero strong{font-size:clamp(34px,6vw,58px);color:#2dd4bf}
.stamp{display:flex;justify-content:center;padding:26px 0}.stampbox{border:5px double #2dd4bf;border-radius:14px;padding:20px 34px;transform:rotate(-6deg);text-align:center;color:#2dd4bf}.stampbox span{display:block;letter-spacing:3px;font-weight:800}.stampbox strong{color:#2dd4bf}
.row{display:flex;flex-wrap:wrap;gap:8px 14px;justify-content:space-between;padding:13px 16px;border-radius:16px;background:rgba(255,255,255,.055);margin-top:10px;border:1px solid rgba(255,255,255,.08)}
.row small{color:#a9bfb4;flex:1 1 220px;overflow-wrap:anywhere}.row b{color:#2dd4bf;overflow-wrap:anywhere}
textarea{width:100%;min-height:150px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#0c141a;color:#eef6f2;padding:14px;font-family:ui-monospace,monospace;font-size:13px}
.btn{border:0;border-radius:999px;padding:13px 26px;font-weight:800;background:linear-gradient(90deg,#2dd4bf,#2dd4bfbb);color:#0a1408;cursor:pointer;margin-top:12px;font-size:16px}
pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#0c141a;border-radius:16px;padding:16px;font-size:12.5px;max-height:420px;overflow:auto}
.note{color:#a9bfb4;font-size:14px;line-height:1.6;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 12px">ARA 1518</strong><span style="padding:8px 6px" data-i18n="localOnly"></span></div>
<nav class="pill" aria-label="Language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid"><section class="card"><h2 data-i18n="hero"></h2><div class="hero stamp"><div class="stampbox"><span>LGPD · GDPR</span><strong id="headline">–</strong></div></div></section>
<section class="card"><div class="stats">
<div class="stat"><span data-i18n="stat1"></span><b id="s1">–</b></div>
<div class="stat"><span data-i18n="stat2"></span><b id="s2">–</b></div>
<div class="stat"><span data-i18n="stat3"></span><b id="s3">–</b></div>
<div class="stat"><span data-i18n="stat4"></span><b id="s4">–</b></div>
</div></section></div>
<section class="card" style="margin-top:16px"><h2 data-i18n="rowsTitle"></h2><div id="rows"></div></section>
<section class="card" style="margin-top:16px"><h2 data-i18n="tryTitle"></h2><p class="note" data-i18n="tryHint"></p>
<textarea id="input" aria-label="JSON"></textarea><br><button class="btn" id="run" data-i18n="run"></button><p id="msg" class="note"></p>
<h3 data-i18n="resultTitle"></h3><pre id="out"></pre></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{"title": "LGPD Request Builder", "subtitle": "Stamp out a clear data-subject request letter in minutes.", "hero": "Request stamp", "stat1": "Completeness", "stat2": "Deadline (days)", "stat3": "Data categories", "stat4": "Checklist items", "rowsTitle": "Before you send — checklist", "tryTitle": "Try it with your data", "tryHint": "Paste JSON with full_name, company, request_type, data_categories, jurisdiction (BR/EU) and language (en/pt/es).", "run": "Build letter", "ok": "Updated locally.", "err": "Invalid JSON or values — check the example shape.", "resultTitle": "Full result (JSON)", "limits": "Educational letter builder only — not legal advice, not a law firm and not a substitute for a lawyer or the official regulator (e.g. ANPD in Brazil). Review the letter, never send sensitive documents beyond what is strictly needed to prove identity, and verify current rights and deadlines in official sources.", "localOnly": "Local only · 127.0.0.1 · no cloud, no telemetry"},
pt:{"title": "Montador de Pedidos LGPD", "subtitle": "Carimbe uma carta clara de pedido do titular de dados em minutos.", "hero": "Carimbo do pedido", "stat1": "Completude", "stat2": "Prazo (dias)", "stat3": "Categorias de dados", "stat4": "Itens da lista", "rowsTitle": "Antes de enviar — lista", "tryTitle": "Teste com seus dados", "tryHint": "Cole JSON com full_name, company, request_type, data_categories, jurisdiction (BR/EU) e language (en/pt/es).", "run": "Montar carta", "ok": "Atualizado localmente.", "err": "JSON ou valores inválidos — confira o formato do exemplo.", "resultTitle": "Resultado completo (JSON)", "limits": "Apenas montador educacional de cartas — não é aconselhamento jurídico, não é escritório de advocacia e não substitui advogado nem o órgão oficial (ex.: ANPD no Brasil). Revise a carta, nunca envie documentos sensíveis além do estritamente necessário para provar identidade e confirme direitos e prazos atuais em fontes oficiais.", "localOnly": "Só local · 127.0.0.1 · sem nuvem, sem telemetria"},
es:{"title": "Armador de Solicitudes LGPD", "subtitle": "Sella una carta clara de solicitud del titular de datos en minutos.", "hero": "Sello de la solicitud", "stat1": "Completitud", "stat2": "Plazo (días)", "stat3": "Categorías de datos", "stat4": "Ítems de la lista", "rowsTitle": "Antes de enviar — lista", "tryTitle": "Pruébalo con tus datos", "tryHint": "Pega JSON con full_name, company, request_type, data_categories, jurisdiction (BR/EU) y language (en/pt/es).", "run": "Armar carta", "ok": "Actualizado localmente.", "err": "JSON o valores no válidos: revisa el formato del ejemplo.", "resultTitle": "Resultado completo (JSON)", "limits": "Solo un armador educativo de cartas: no es asesoramiento legal, no es un bufete ni sustituye a un abogado o al regulador oficial (p. ej. la ANPD en Brasil). Revisa la carta, nunca envíes documentos sensibles más allá de lo estrictamente necesario para probar identidad y verifica derechos y plazos actuales en fuentes oficiales.", "localOnly": "Solo local · 127.0.0.1 · sin nube ni telemetría"},
};
const EXAMPLE={"full_name": "Maria Example", "company": "Shop Example Ltda.", "request_type": "access", "data_categories": ["purchase history", "contact data"], "jurisdiction": "BR", "language": "en"};
let lang=localStorage.getItem("ara1518-lang")||"en"; if(!I18N[lang])lang="en";
let data=null;
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;");}
function render(){ if(!data)return;
 document.getElementById("headline").textContent=data.headline;
 data.stats.forEach(function(s,i){document.getElementById("s"+(i+1)).textContent=s.value;});
 document.getElementById("rows").innerHTML=data.rows.map(function(r){
   return '<div class="row"><strong>'+esc(r.title)+'</strong><small>'+esc(r.detail)+'</small><b>'+esc(r.value)+'</b></div>';}).join("");
 document.getElementById("out").textContent=JSON.stringify(data,null,2);
 var arc=document.getElementById("arc"); if(arc&&data.score){arc.style.strokeDashoffset=String(408*(1-(data.score-300)/700));}
}
function apply(){document.documentElement.lang=(lang==="pt"?"pt-BR":lang);
 document.querySelectorAll("[data-i18n]").forEach(function(e){e.textContent=I18N[lang][e.dataset.i18n];});
 document.querySelectorAll("[data-lang]").forEach(function(b){b.classList.toggle("on",b.dataset.lang===lang);});
 render();}
document.querySelectorAll("[data-lang]").forEach(function(b){b.onclick=function(){lang=b.dataset.lang;localStorage.setItem("ara1518-lang",lang);apply();};});
document.getElementById("run").onclick=async function(){try{
 var r=await fetch("/api/build",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw new Error("bad"); data=await r.json(); render();
 document.getElementById("msg").textContent=I18N[lang].ok;
}catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
document.getElementById("input").value=JSON.stringify(EXAMPLE,null,2);
fetch("/api/demo").then(function(r){return r.json();}).then(function(d){data=d;apply();});
apply();
</script></body></html>
'''
