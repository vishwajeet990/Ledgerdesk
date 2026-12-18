<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Ledgerdesk: Invoices, Stock and Sales</title>
<meta name="claude:search" content="Small business billing app for making invoices with PDF download, tracking stock, viewing daily, weekly, monthly and yearly sales, and getting alerts for overdue payments with late fees. Light and dark mode.">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap" rel="stylesheet">
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
<style>
:root{--paper:#FBFAF6;--ink:#1E2430;--muted:#6B6F7A;--rule:#DCD7CA;--card:#FFFFFF;--accent:#1F4E79;--stamp:#B3262E;--ok:#2E6B4F;--low:#FBEFD9}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--paper:#15171C;--ink:#E9E6DD;--muted:#9A9EA8;--rule:#2E323C;--card:#1C1F26;--accent:#8FB8E0;--stamp:#EC7F88;--ok:#7CC29B;--low:#3A3120}}
:root[data-theme="dark"]{--paper:#15171C;--ink:#E9E6DD;--muted:#9A9EA8;--rule:#2E323C;--card:#1C1F26;--accent:#8FB8E0;--stamp:#EC7F88;--ok:#7CC29B;--low:#3A3120}
[hidden]{display:none!important}
*{box-sizing:border-box}
body{margin:0;min-height:100%;background:var(--paper);color:var(--ink);font:15px/1.5 "IBM Plex Sans",system-ui,sans-serif;padding:max(14px,env(safe-area-inset-top,0px)) 16px 40px}
h1,h2{font-family:Newsreader,Georgia,serif;font-weight:600;margin:0}
h1{font-size:30px;line-height:1.1}
h2{font-size:20px;margin:0 0 12px}
main{max-width:1040px;margin:0 auto}
.mast{max-width:1040px;margin:0 auto;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:12px;border-bottom:1px solid var(--rule)}
.tabs{display:flex;gap:4px;overflow-x:auto}
.tabs button{background:none;border:0;border-radius:0;padding:10px 12px;color:var(--muted);border-bottom:2px solid transparent;white-space:nowrap}
.tabs button[aria-selected="true"]{color:var(--ink);border-color:var(--accent)}
.panel{margin-top:18px;display:grid;gap:16px}
.card{background:var(--card);border:1px solid var(--rule);border-radius:6px;padding:18px}
.flush{padding:0;overflow:hidden}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin-bottom:12px}
.wide{grid-column:1/-1}
label{display:grid;gap:4px;font-size:13px;color:var(--muted)}
input,select{font:inherit;color:var(--ink);background:var(--paper);border:1px solid var(--rule);border-radius:4px;padding:8px 10px;min-width:0;width:100%}
input:focus,select:focus,button:focus-visible,a:focus-visible{outline:2px solid var(--accent);outline-offset:1px}
button{font:inherit;border-radius:4px;padding:8px 12px;cursor:pointer;border:1px solid var(--rule);background:var(--card);color:var(--ink)}
button.primary{background:var(--accent);border-color:var(--accent);color:var(--card);margin-top:12px}
button.ghost{background:none}
.row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.between{justify-content:space-between}
.muted{color:var(--muted);font-size:13px}
.seg{display:inline-flex}
.seg button{border-radius:0;margin-right:-1px}
.seg button[aria-pressed="true"]{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}
.kpi{background:var(--card);border:1px solid var(--rule);border-radius:6px;padding:14px}
.kpi span{display:block;color:var(--muted);font-size:13px}
.kpi b{font:500 26px/1.2 Newsreader,Georgia,serif;font-variant-numeric:tabular-nums}
.bars{list-style:none;margin:0;padding:0}
.bars li{display:grid;grid-template-columns:110px 1fr 120px;gap:12px;align-items:center;padding:7px 0;border-bottom:1px dotted var(--rule);font-variant-numeric:tabular-nums}
.bar{height:10px;background:var(--rule);border-radius:2px;overflow:hidden}
.bar i{display:block;height:100%;background:var(--accent)}
.amt{text-align:right}
.scroll{overflow-x:auto}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
th,td{padding:10px 12px;border-bottom:1px solid var(--rule);text-align:left;vertical-align:middle;font-size:14px}
th{font-size:12px;color:var(--muted);font-weight:500}
.n{text-align:right}
.acts{white-space:nowrap}
.acts button,.acts a{font-size:13px;padding:5px 8px;margin:2px 0}
.acts a{border:1px solid var(--rule);border-radius:4px;color:var(--accent);text-decoration:none}
.acts input{width:90px;display:inline-block;margin-right:4px}
.paid{color:var(--ok);font-size:13px}
.stamp{display:inline-block;border:1.5px solid var(--stamp);color:var(--stamp);padding:0 6px;border-radius:3px;font-size:12px;font-weight:600;transform:rotate(-2deg)}
.stamp.sm{font-size:11px}
tr.low td{background:var(--low)}
.badge{font-size:11px;background:var(--stamp);color:#fff;border-radius:9px;padding:0 6px;margin-left:4px}
.empty{color:var(--muted);text-align:center;padding:24px}
.alarm{max-width:1040px;margin:16px auto 0;border:1px solid var(--stamp);border-left-width:6px;border-radius:6px;padding:14px 16px;display:grid;gap:8px}
.alarm ul{margin:0;padding:0;list-style:none;display:grid;gap:6px}
.alarm li{font-size:14px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.alarm a{color:var(--accent)}
.line{display:grid;grid-template-columns:2fr 1.4fr .6fr .8fr auto;gap:8px;margin-bottom:8px}
#toast{position:fixed;left:50%;bottom:20px;transform:translate(-50%,120px);background:var(--ink);color:var(--paper);padding:10px 16px;border-radius:6px;transition:transform .25s;font-size:14px;max-width:90vw;z-index:9}
#toast.show{transform:translate(-50%,0)}
@media (max-width:640px){.line{grid-template-columns:1fr 1fr}.line .li-item{grid-column:1/-1}.bars li{grid-template-columns:80px 1fr 100px}}
</style>
</head>
<body>
<header class="mast">
  <h1 id="bizName">Ledgerdesk</h1>
  <nav class="tabs" role="tablist">
    <button role="tab" data-tab="sales" aria-selected="true">Sales</button>
    <button role="tab" data-tab="invoices" aria-selected="false">Invoices</button>
    <button role="tab" data-tab="stock" aria-selected="false">Stock<span id="lowCount" class="badge">0</span></button>
    <button role="tab" data-tab="settings" aria-selected="false">Settings</button>
  </nav>
</header>

<section id="alarm" class="alarm" hidden aria-live="polite">
  <div class="row between"><div><strong>Late payments</strong> <span id="alarmText"></span></div><button id="ringBtn" class="ghost">Ring alarm</button></div>
  <ul id="alarmList"></ul>
</section>

<main>
<section id="sales" class="panel">
  <div class="row"><div class="seg" role="group" aria-label="Period">
    <button data-period="day">Daily</button><button data-period="week">Weekly</button><button data-period="month">Monthly</button><button data-period="year">Yearly</button>
  </div></div>
  <div id="kpis" class="kpis"></div>
  <h2 id="periodTitle"></h2>
  <ul id="bars" class="bars"></ul>
</section>

<section id="invoices" class="panel" hidden>
  <div id="invBox" class="card">
    <h2>New invoice</h2>
    <div class="grid">
      <label>Customer<input id="fCust" placeholder="Customer name"></label>
      <label>Phone<input id="fPhone" inputmode="tel" placeholder="Mobile number"></label>
      <label>Invoice date<input id="fDate" type="date"></label>
      <label>Due date<input id="fDue" type="date"></label>
      <label>GST %<input id="fTax" type="number" min="0" step="0.5"></label>
      <label>Discount (₹)<input id="fDisc" type="number" min="0" step="0.01"></label>
    </div>
    <div id="lines"></div>
    <div class="row between"><button id="addLine" class="ghost">+ Add line</button><span id="preview" class="muted"></span></div>
    <button id="createInv" class="primary">Create invoice</button>
  </div>
  <div class="card flush"><div class="scroll"><table>
    <thead><tr><th>No.</th><th>Customer</th><th>Date</th><th>Due</th><th class="n">Total</th><th class="n">Late fee</th><th class="n">Amount due</th><th>Status</th><th></th></tr></thead>
    <tbody id="invRows"></tbody>
  </table></div></div>
</section>

<section id="stock" class="panel" hidden>
  <div class="card">
    <h2>Add item</h2>
    <div class="grid">
      <label>Item name<input id="iName"></label>
      <label>SKU<input id="iSku"></label>
      <label>Unit<input id="iUnit" placeholder="pcs"></label>
      <label>Rate (₹)<input id="iRate" type="number" min="0" step="0.01"></label>
      <label>Opening stock<input id="iStock" type="number" min="0"></label>
      <label>Reorder at<input id="iReorder" type="number" min="0"></label>
    </div>
    <button id="addItem" class="primary">Add item</button>
  </div>
  <div class="card flush"><div class="scroll"><table>
    <thead><tr><th>SKU</th><th>Item</th><th class="n">Rate</th><th class="n">Stock</th><th>Restock</th></tr></thead>
    <tbody id="stockRows"></tbody>
  </table></div></div>
</section>

<section id="settings" class="panel" hidden>
  <div class="card">
    <h2>Business details</h2>
    <div class="grid">
      <label>Business name<input id="s_biz"></label>
      <label>Phone<input id="s_phone"></label>
      <label class="wide">Address<input id="s_address"></label>
      <label>GSTIN<input id="s_gstin"></label>
    </div>
    <h2>Tax and late fees</h2>
    <div class="grid">
      <label>Default GST %<input id="s_taxPct" type="number" min="0" step="0.5"></label>
      <label>Late fee per day (%)<input id="s_lateFeePct" type="number" min="0" step="0.1"></label>
      <label>Grace days<input id="s_graceDays" type="number" min="0"></label>
      <label>Late fee cap (% of invoice)<input id="s_maxLatePct" type="number" min="0"></label>
    </div>
    <div class="row"><button id="saveSettings" class="primary">Save settings</button><button id="backup" class="ghost">Download backup (JSON)</button></div>
  </div>
</section>
</main>
<div id="toast" role="status" aria-live="polite"></div>

<script type="module">
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const KEY='ledgerdesk-v1';
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pad=n=>String(n).padStart(2,'0');
const ymd=d=>`${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())}`;
const today=()=>ymd(new Date());
const addDays=n=>ymd(new Date(Date.now()+n*864e5));
const r2=n=>Math.round(n*100)/100;
const RS=n=>'Rs. '+Number(n||0).toLocaleString('en-IN',{minimumFractionDigits:2,maximumFractionDigits:2});
const INR=n=>'₹'+RS(n).slice(4);
const daysBetween=(a,b)=>Math.round((new Date(b+'T00:00')-new Date(a+'T00:00'))/864e5);
const uid=()=>Math.random().toString(36).slice(2,8)+Date.now().toString(36);
const blank={items:[],invoices:[],settings:{biz:'',address:'',phone:'',gstin:'',taxPct:18,lateFeePct:1,graceDays:0,maxLatePct:10,seq:0}};
let S=null;
try{S=JSON.parse(localStorage.getItem(KEY));}catch(e){}
S=Object.assign(structuredClone(blank),S||{});
S.settings=Object.assign(structuredClone(blank.settings),S.settings||{});
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){toast('Browser storage is off, so this data will not be kept.');}};
const dlP=Promise.resolve().then(()=>window.claude?.use('downloads')).catch(()=>null);

let tt;
function toast(m){const t=$('#toast');t.textContent=m;t.classList.add('show');clearTimeout(tt);tt=setTimeout(()=>t.classList.remove('show'),3200);}

function calc(inv){
  const sub=inv.lines.reduce((a,l)=>a+l.qty*l.rate,0), base=sub-inv.disc, tax=r2(base*inv.taxPct/100), total=r2(base+tax);
  const {graceDays,lateFeePct,maxLatePct}=S.settings;
  const days=inv.paid?0:daysBetween(inv.due,today())-graceDays;
  const fee=days>0?r2(Math.min(total*lateFeePct/100*days,total*maxLatePct/100)):0;
  return{sub:r2(sub),tax,total,fee,days:Math.max(days,0),due:inv.paid?inv.paidAmt:r2(total+fee)};
}
function keyOf(ds,p){
  if(p==='day')return ds; if(p==='month')return ds.slice(0,7); if(p==='year')return ds.slice(0,4);
  const d=new Date(ds+'T00:00'); d.setDate(d.getDate()-((d.getDay()+6)%7)); return ymd(d);
}
function bucketKeys(p,n){
  const t=new Date(),y=t.getFullYear(),m=t.getMonth(),dd=t.getDate(),out=[];
  for(let i=n-1;i>=0;i--){
    const d=p==='day'?new Date(y,m,dd-i):p==='week'?new Date(y,m,dd-7*i):p==='month'?new Date(y,m-i,1):new Date(y-i,0,1);
    out.push(keyOf(ymd(d),p));
  }
  return [...new Set(out)];
}

let period='month';
function renderSales(){
  $$('[data-period]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.period===period));
  const N={day:14,week:8,month:12,year:5}[period], keys=bucketKeys(period,N), map={};
  keys.forEach(k=>map[k]={sales:0,collected:0,out:0,n:0});
  S.invoices.forEach(inv=>{const m=map[keyOf(inv.date,period)]; if(!m)return; const c=calc(inv); m.sales+=c.total; m.n++; if(inv.paid)m.collected+=inv.paidAmt; else m.out+=c.due;});
  const cur=map[keys[keys.length-1]];
  $('#kpis').innerHTML=[[`Sales this ${period}`,INR(cur.sales)],['Collected',INR(cur.collected)],['Outstanding',INR(cur.out)],['Invoices',cur.n]]
    .map(([l,v])=>`<div class="kpi"><span>${l}</span><b>${v}</b></div>`).join('');
  const max=Math.max(...keys.map(k=>map[k].sales),1);
  $('#periodTitle').textContent=`Last ${N} ${period==='day'?'days':period+'s'}`;
  $('#bars').innerHTML=keys.map(k=>`<li><span>${esc(k)}</span><span class="bar"><i style="width:${(map[k].sales/max*100).toFixed(1)}%"></i></span><span class="amt">${INR(map[k].sales)}</span></li>`).join('');
}
$$('[data-period]').forEach(b=>b.addEventListener('click',()=>{period=b.dataset.period;renderSales();}));

function waHref(inv,c){
  let p=(inv.phone||'').replace(/\D/g,''); if(!p)return'';
  if(p.length===10)p='91'+p;
  return `https://wa.me/${p}?text=${encodeURIComponent(`Dear ${inv.cust}, invoice ${inv.no} for ${RS(c.due)} was due on ${inv.due} and is overdue. Please pay at the earliest. Thank you, ${S.settings.biz||''}.`)}`;
}
function renderInvoices(){
  $('#invRows').innerHTML=S.invoices.slice().reverse().map(inv=>{
    const c=calc(inv), wa=!inv.paid&&c.days>0?waHref(inv,c):'';
    const st=inv.paid?`<span class="paid">Paid ${esc(inv.paidOn)}</span>`:c.days>0?`<span class="stamp">Overdue ${c.days}d</span>`:'<span class="muted">Unpaid</span>';
    return `<tr><td>${esc(inv.no)}</td><td>${esc(inv.cust)}</td><td>${esc(inv.date)}</td><td>${esc(inv.due)}</td><td class="n">${INR(c.total)}</td><td class="n">${c.fee?INR(c.fee):'–'}</td><td class="n"><b>${INR(c.due)}</b></td><td>${st}</td><td class="acts"><button data-act="pdf" data-id="${inv.id}">PDF</button> <button data-act="pay" data-id="${inv.id}">${inv.paid?'Undo paid':'Mark paid'}</button> ${wa?`<a href="${wa}" target="_blank" rel="noopener">WhatsApp reminder</a> `:''}<button data-act="del" data-id="${inv.id}">Delete</button></td></tr>`;
  }).join('')||'<tr><td colspan="9" class="empty">No invoices yet. Create one above.</td></tr>';
}
function renderStock(){
  $('#stockRows').innerHTML=S.items.map(it=>{const low=it.stock<=it.reorder;return `<tr class="${low?'low':''}"><td>${esc(it.sku)}</td><td>${esc(it.name)} <span class="muted">${esc(it.unit)}</span></td><td class="n">${INR(it.rate)}</td><td class="n">${it.stock}${low?' <span class="stamp sm">Low</span>':''}</td><td class="acts"><input type="number" min="1" placeholder="Qty" data-restock="${it.id}" aria-label="Quantity to add"><button data-act="restock" data-id="${it.id}">Add stock</button> <button data-act="delItem" data-id="${it.id}">Delete</button></td></tr>`;}).join('')
    ||'<tr><td colspan="5" class="empty">No items yet. Add your first item above.</td></tr>';
  $('#lowCount').textContent=S.items.filter(i=>i.stock<=i.reorder).length;
}
function renderAlarm(){
  const late=S.invoices.map(inv=>({inv,c:calc(inv)})).filter(x=>!x.inv.paid&&x.c.days>0);
  $('#alarm').hidden=!late.length;
  if(!late.length)return;
  $('#alarmText').textContent=`${late.length} overdue invoice${late.length>1?'s':''}, ${INR(late.reduce((a,x)=>a+x.c.due,0))} to collect with late fees.`;
  $('#alarmList').innerHTML=late.map(({inv,c})=>{const wa=waHref(inv,c);return `<li><b>${esc(inv.no)}</b> ${esc(inv.cust)} <span class="stamp sm">${c.days} days late</span> ${INR(c.due)} ${wa?`<a href="${wa}" target="_blank" rel="noopener">Send WhatsApp reminder</a>`:'<span class="muted">add a phone number to remind</span>'}</li>`;}).join('');
}
let ac=null;
function ring(){
  try{
    ac=ac||new(window.AudioContext||window.webkitAudioContext)();
    [0,.4,.8].forEach(t=>{const o=ac.createOscillator(),g=ac.createGain();o.frequency.value=880;g.gain.setValueAtTime(.12,ac.currentTime+t);g.gain.exponentialRampToValueAtTime(.001,ac.currentTime+t+.3);o.connect(g);g.connect(ac.destination);o.start(ac.currentTime+t);o.stop(ac.currentTime+t+.3);});
  }catch(e){toast('Sound is not available in this view.');}
}

const pickOpts=()=>'<option value="">Custom item…</option>'+S.items.map(i=>`<option value="${i.id}">${esc(i.name)} (stock ${i.stock})</option>`).join('');
function lineRow(){
  const d=document.createElement('div'); d.className='line';
  d.innerHTML=`<select class="li-item" aria-label="Item">${pickOpts()}</select><input class="li-name" placeholder="Item name" aria-label="Item name"><input class="li-qty" type="number" min="1" value="1" aria-label="Quantity"><input class="li-rate" type="number" min="0" step="0.01" placeholder="Rate" aria-label="Rate"><button type="button" class="ghost" aria-label="Remove line">×</button>`;
  d.querySelector('.li-item').addEventListener('change',e=>{const it=S.items.find(i=>i.id===e.target.value); if(it){d.querySelector('.li-name').value=it.name;d.querySelector('.li-rate').value=it.rate;} previewTotal();});
  d.querySelector('button').addEventListener('click',()=>{d.remove();previewTotal();});
  return d;
}
function draft(){
  const lines=$$('#lines .line').map(d=>({itemId:d.querySelector('.li-item').value,name:d.querySelector('.li-name').value.trim(),qty:Math.max(0,+d.querySelector('.li-qty').value||0),rate:Math.max(0,+d.querySelector('.li-rate').value||0)})).filter(l=>l.name&&l.qty>0);
  return{lines,taxPct:Math.max(0,+$('#fTax').value||0),disc:Math.max(0,+$('#fDisc').value||0)};
}
function previewTotal(){
  const c=calc({...draft(),paid:false,due:'9999-12-31'});
  $('#preview').textContent=`Subtotal ${INR(c.sub)} · GST ${INR(c.tax)} · Total ${INR(c.total)}`;
}
function resetForm(){
  $('#fCust').value=''; $('#fPhone').value=''; $('#fDate').value=today(); $('#fDue').value=addDays(15);
  $('#fTax').value=S.settings.taxPct; $('#fDisc').value=0;
  $('#lines').innerHTML=''; $('#lines').append(lineRow()); previewTotal();
}
function createInvoice(){
  const d=draft(), cust=$('#fCust').value.trim();
  if(!cust)return toast('Enter the customer name.');
  if(!d.lines.length)return toast('Add at least one item line.');
  const need={}; d.lines.forEach(l=>{if(l.itemId)need[l.itemId]=(need[l.itemId]||0)+l.qty;});
  for(const id in need){const it=S.items.find(i=>i.id===id); if(it&&need[id]>it.stock)return toast(`Only ${it.stock} of ${it.name} in stock.`);}
  for(const id in need){const it=S.items.find(i=>i.id===id); if(it)it.stock-=need[id];}
  const n=++S.settings.seq;
  const inv={id:uid(),no:`INV-${new Date().getFullYear()}-${String(n).padStart(4,'0')}`,date:$('#fDate').value||today(),due:$('#fDue').value||today(),cust,phone:$('#fPhone').value.trim(),lines:d.lines,taxPct:d.taxPct,disc:d.disc,paid:false,paidAmt:0,paidOn:''};
  S.invoices.push(inv); save(); resetForm(); render(); toast(`${inv.no} created.`);
}
function deleteInvoice(id){
  const inv=S.invoices.find(i=>i.id===id); if(!inv)return;
  inv.lines.forEach(l=>{const it=S.items.find(x=>x.id===l.itemId); if(it)it.stock+=l.qty;});
  S.invoices=S.invoices.filter(i=>i!==inv); save(); render(); toast('Invoice deleted and stock restored.');
}
function addItem(){
  const name=$('#iName').value.trim(); if(!name)return toast('Enter an item name.');
  S.items.push({id:uid(),name,sku:$('#iSku').value.trim()||'SKU-'+(S.items.length+1),unit:$('#iUnit').value.trim()||'pcs',rate:Math.max(0,+$('#iRate').value||0),stock:Math.max(0,+$('#iStock').value||0),reorder:Math.max(0,+$('#iReorder').value||0)});
  ['#iName','#iSku','#iUnit','#iRate','#iStock','#iReorder'].forEach(s=>$(s).value='');
  save(); render(); toast(name+' added to stock.');
}
function deleteItem(id){S.items=S.items.filter(i=>i.id!==id); save(); render(); toast('Item deleted.');}

function buildPDF(inv){
  const {jsPDF}=window.jspdf, doc=new jsPDF({unit:'mm',format:'a4'}), s=S.settings, c=calc(inv);
  const T=(t,x,y,o)=>doc.text(String(t),x,y,o||{});
  doc.setFont('helvetica','bold').setFontSize(16); T(s.biz||'Your Business',14,18);
  doc.setFont('helvetica','normal').setFontSize(9);
  let y=23; [s.address,s.phone&&'Phone: '+s.phone,s.gstin&&'GSTIN: '+s.gstin].filter(Boolean).forEach(t=>{T(t,14,y);y+=4.5;});
  doc.setFont('helvetica','bold').setFontSize(20); T('INVOICE',196,18,{align:'right'});
  doc.setFont('helvetica','normal').setFontSize(9);
  T('No: '+inv.no,196,25,{align:'right'}); T('Date: '+inv.date,196,30,{align:'right'}); T('Due: '+inv.due,196,35,{align:'right'});
  doc.line(14,44,196,44);
  doc.setFont('helvetica','bold'); T('Bill to',14,52); doc.setFont('helvetica','normal'); T(inv.cust,14,58);
  if(inv.phone)T('Phone: '+inv.phone,14,63);
  let t=76; doc.setFont('helvetica','bold');
  T('#',14,t); T('Item',24,t); T('Qty',128,t,{align:'right'}); T('Rate',160,t,{align:'right'}); T('Amount',196,t,{align:'right'});
  doc.line(14,t+2,196,t+2); doc.setFont('helvetica','normal');
  inv.lines.forEach((l,i)=>{t+=7;T(i+1,14,t);T(l.name.slice(0,55),24,t);T(l.qty,128,t,{align:'right'});T(RS(l.rate),160,t,{align:'right'});T(RS(l.qty*l.rate),196,t,{align:'right'});});
  t+=4; doc.line(14,t,196,t);
  const rows=[['Subtotal',RS(c.sub)],['Discount','-'+RS(inv.disc)],['GST @ '+inv.taxPct+'%',RS(c.tax)],['Total',RS(c.total)]];
  if(!inv.paid&&c.fee)rows.push([`Late fee (${c.days} days)`,RS(c.fee)]);
  rows.push([inv.paid?'Paid':'Amount due',RS(c.due)]);
  rows.forEach(([k,v],i)=>{t+=6.5;doc.setFont('helvetica',i===rows.length-1||k==='Total'?'bold':'normal');T(k,150,t,{align:'right'});T(v,196,t,{align:'right'});});
  doc.setFont('helvetica','bold').setFontSize(12); T(inv.paid?'PAID on '+inv.paidOn:'UNPAID',14,t);
  doc.setFont('helvetica','normal').setFontSize(9); T('Thank you for your business.',14,t+12);
  return doc;
}
async function pdfFor(inv){
  const doc=buildPDF(inv), blob=doc.output('blob'), name=inv.no+'.pdf';
  const dl=await dlP;
  if(!dl){window.open(URL.createObjectURL(blob),'_blank','noopener');return toast('Saving is off in this view, so the PDF opened in a new tab.');}
  try{await dl.save({filename:name,data:blob});toast('Saved '+name+'.');}
  catch(e){toast(e&&e.code==='declined'?'Download cancelled.':'Could not save the PDF here.');}
}
async function backup(){
  const dl=await dlP;
  if(!dl)return toast('Backup download is not available in this view.');
  try{await dl.save({filename:`ledgerdesk-backup-${today()}.json`,data:JSON.stringify(S,null,2)});toast('Backup saved.');}
  catch(e){toast('Backup not saved.');}
}

function loadSettings(){const s=S.settings;['biz','address','phone','gstin'].forEach(k=>$('#s_'+k).value=s[k]||'');['taxPct','lateFeePct','graceDays','maxLatePct'].forEach(k=>$('#s_'+k).value=s[k]);}
function saveSettings(){
  const s=S.settings;
  ['biz','address','phone','gstin'].forEach(k=>s[k]=$('#s_'+k).value.trim());
  ['taxPct','lateFeePct','graceDays','maxLatePct'].forEach(k=>s[k]=Math.max(0,+$('#s_'+k).value||0));
  save(); render(); toast('Settings saved.');
}

function render(){
  $('#bizName').textContent=S.settings.biz||'Ledgerdesk';
  renderSales(); renderInvoices(); renderStock(); renderAlarm();
  $$('#lines .li-item').forEach(s=>{const v=s.value;s.innerHTML=pickOpts();s.value=v;});
}

document.addEventListener('click',e=>{
  const b=e.target.closest('[data-act]'); if(!b)return;
  const id=b.dataset.id, a=b.dataset.act;
  if(a==='pdf')return pdfFor(S.invoices.find(i=>i.id===id));
  if(a==='pay'){
    const inv=S.invoices.find(i=>i.id===id);
    if(inv.paid){inv.paid=false;inv.paidAmt=0;inv.paidOn='';}
    else{inv.paidAmt=calc(inv).due;inv.paid=true;inv.paidOn=today();}
    save(); return render();
  }
  if(a==='restock'){
    const input=$(`[data-restock="${id}"]`), q=+input.value;
    if(!(q>0))return toast('Enter a quantity to add.');
    S.items.find(i=>i.id===id).stock+=q; input.value=''; save(); return render();
  }
  if(a==='del'||a==='delItem'){
    if(!b.dataset.armed){b.dataset.armed='1';b.textContent='Sure?';setTimeout(()=>{delete b.dataset.armed;b.textContent='Delete';},3000);return;}
    return a==='del'?deleteInvoice(id):deleteItem(id);
  }
});

$$('.tabs button').forEach(b=>b.addEventListener('click',()=>{
  $$('.tabs button').forEach(x=>x.setAttribute('aria-selected',x===b));
  $$('main > section').forEach(p=>p.hidden=p.id!==b.dataset.tab);
}));
$('#addLine').addEventListener('click',()=>{$('#lines').append(lineRow());previewTotal();});
$('#invBox').addEventListener('input',previewTotal);
$('#createInv').addEventListener('click',createInvoice);
$('#addItem').addEventListener('click',addItem);
$('#saveSettings').addEventListener('click',saveSettings);
$('#backup').addEventListener('click',backup);
$('#ringBtn').addEventListener('click',ring);

$('#fDate').value=today();
resetForm(); loadSettings(); render();
setInterval(renderAlarm,60000);
</script>
</body>
</html>
