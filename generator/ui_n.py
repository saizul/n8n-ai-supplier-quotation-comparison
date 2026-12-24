"""Custom web UI for project N (AI Supplier Quotation Comparison).
Served by the n8n main workflow through Respond to Webhook. Apple-like light glass, responsive, no emoji/icons on buttons."""
import json as _json
from ui_b import page

N8N = "https://n8n.saizul.com"
API = N8N + "/webhook/quotation-comparison-api"
REPO = "https://github.com/saizul/n8n-ai-supplier-quotation-comparison"

SAMPLES = [
    {"label": "Office setup, 3 quotes (one in Bangla)", "need": "20 pcs office chair, mesh back\n10 pcs office desk, 4 ft\n50 ream A4 paper, 80 gsm\n2 pcs file cabinet, 3 drawer", "rates": "", "deadline": 14, "today": "2026-12-24",
     "quotes": [
         "Quotation from Rongdhonu Office Mart (fictional)\nDate: 20 December 2026\nOffice chair mesh back - 20 pcs x 5,200 = 104,000\nOffice desk 4 ft - 10 pcs x 7,800 = 78,000\nA4 paper 80 gsm - 50 reams x 520 = 26,000\nFile cabinet 3 drawer - 2 pcs x 9,500 = 19,000\nTotal 227,000. VAT 5% extra.\nDelivery charge 3,000, delivery in 7 days\n50% advance, balance after delivery\nValid until 10 January 2027",
         "Meghna Supplies here, date 18 Dec 2026. Our price for you:\nmesh chair Tk 4,950/pc, desk 4 ft Tk 8,100 each\nA4 paper 80 gsm Tk 2,450 per box (5 reams in a box)\nfile cabinet not available right now\nPrices including VAT, free delivery in 8 working days\n30% advance. Offer valid for 15 days",
         "শাপলা ট্রেডার্স (কাল্পনিক)\nতারিখ: ১ ডিসেম্বর ২০২৬\nঅফিস চেয়ার মেশ ২০টি x ৫,১০০ = ১,০২,০০০\nঅফিস ডেস্ক ৪ ফুট ১০টি x ৭,৬০০ = ৭৬,০০০\nএ৪ কাগজ ৮০ জিএসএম ৫০ রিম x ৫৩০ = ২৬,৫০০\nফাইল কেবিনেট ৩ ড্রয়ার ২টি x ৯,২০০ = ১৮,৪০০\nসর্বমোট ২,৩২,৯০০ টাকা, ভ্যাট সহ\nডেলিভারি খরচ ২,৫০০ টাকা, ১০ দিনে ডেলিভারি\n৪০% অগ্রিম\nমেয়াদ ৩১ ডিসেম্বর ২০২৬ পর্যন্ত"]},
    {"label": "Packaging, one quote in USD", "need": "5000 pcs corrugated box, 12 inch\n60 roll packing tape, 48 mm\n40 kg stretch film", "rates": "USD 122.5", "deadline": 21, "today": "2026-12-24",
     "quotes": [
         "PadmaPack Industries (fictional) quotation, 22 December 2026\nCorrugated box 12 inch: 5,000 pcs @ Tk 28 = 140,000\nPacking tape 48 mm: 5 dozen @ Tk 1,020 per dozen = 5,100\nStretch film: 40 kg @ Tk 260 = 10,400\nGrand total Tk 155,500 excluding VAT 15%\nTransport Tk 4,000. Delivery 10 days. 30 days credit.\nValid until 31 January 2027",
         "BlueRiver Packaging Ltd (fictional)\nOffer date 21/12/2026\nCorrugated box 12 inch - USD 21.50 per 100 pcs\nPacking tape 48 mm - USD 0.72 per roll\nStretch film - USD 2.05 per kg\nPrices include VAT. Freight USD 60. Lead time 18 days.\n100% advance. Valid 30 days."]},
    {"label": "Wrong sums and an expired quote", "need": "12 pcs ceiling fan, 56 inch\n40 pcs LED bulb, 12 w\n300 metre electric cable, 2.5 mm", "rates": "", "deadline": 10, "today": "2026-12-24",
     "quotes": [
         "Jamuna Electric House (fictional) - 19 Dec 2026\nCeiling fan 56 inch, 12 pcs x 3,150 = 38,700\nLED bulb 12 W, 40 pcs x 210 = 8,400\nCable 2.5 mm, 300 metre x 62 = 18,600\nTotal 64,800 with VAT\nFree delivery within 3 days, cash on delivery\nValid till 5 January 2027",
         "Karnaphuli Lights (fictional) - 1 Nov 2026\nFan 56 inch 12 pcs at 2,980 = 35,760\nLED bulb 9 W 40 pcs at 165 = 6,600\nElectric cable 2.5 mm 300 metre at 58 = 17,400\nTotal 59,760, VAT included, delivery 5 days, delivery charge 800\n20% advance. Valid until 30 November 2026",
         "Teesta Traders (fictional) - 23 Dec 2026\nCeiling fan 56 inch: 10 pcs x 3,050 = 30,500\nLED bulb 12 W: 40 pcs x 195 = 7,800\nCable 2.5 mm: 300 metre x 64 = 19,200\nTotal 57,500\nDelivery charge 1,200, 6 days. 50% advance"]},
]

EXTRA_CSS = r"""
#out{min-width:0}.card,.tbl{min-width:0;max-width:100%}
textarea{min-height:96px;font-size:13.5px}.q textarea{min-height:128px}
.samples{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 14px}
.fict{margin:0 0 14px;padding:12px 16px;border-radius:14px;background:#fff8e6;border:1px solid #f3d995;color:#6b4e00;font-size:13px;line-height:1.55}
.fb{margin:0 0 12px;padding:10px 14px;border-radius:14px;background:#f1efff;border:1px solid #d9d4fb;color:#3d379b;font-size:13px}
.q{margin-top:10px}.q .hd label{margin:0}.hd{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:6px}.hd h3{margin:0}.hd .sm{flex:none}
.row4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}@media(max-width:480px){.row4{grid-template-columns:repeat(2,minmax(0,1fr))}}.row4 label{font-size:11.5px;margin:0 0 5px}
.win{padding:20px 22px;border-radius:22px;color:#fff;background:linear-gradient(135deg,#0a84ff,#5e5ce6);box-shadow:0 24px 50px -28px rgba(10,80,200,.8)}
.win small{display:block;font-size:11.5px;letter-spacing:.08em;font-weight:650;opacity:.85}.win b{display:block;font-size:25px;letter-spacing:-.02em;margin:4px 0 6px;line-height:1.2}.win span{font-size:14px;opacity:.95}
.win.wait{background:linear-gradient(135deg,#b8730a,#d18b1f)}
td.n,th.n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}td.best{background:#eaf7ef;font-weight:700}td.miss{color:#a8262b}
tr.tot td{font-size:14.5px;font-weight:800;background:#f3f8ff}th .rk{display:block;color:var(--blue);font-size:11px}
.bars{display:grid;grid-template-columns:minmax(90px,150px) 1fr 44px;gap:8px 10px;align-items:center;font-size:13px}.bars .t{height:16px;border-radius:8px;background:#eef1f6;overflow:hidden;display:flex}.bars .t i{display:block;height:100%}
.lg{font-size:12px;color:var(--mute);margin-top:10px}.lg span{margin-right:12px;white-space:nowrap}.lg i{display:inline-block;width:9px;height:9px;border-radius:3px;margin-right:5px}
.fl{display:flex;gap:8px;padding:8px 0;border-top:1px solid #eef2f7;font-size:13.5px;line-height:1.5}.fl:first-of-type{border:0}.fl .chip{flex:none;height:21px}
.msg{white-space:pre-wrap;overflow-wrap:anywhere;background:#f6f9ff;border:1px solid #dfe8fb;border-radius:14px;padding:13px 15px;font-size:13.5px;line-height:1.6;margin-top:8px;color:var(--ink2)}
"""

BODY = r"""<div class="wrap">
<div class="top"><span class="kick">LIVE n8n DEMO · 4 CONNECTED WORKFLOWS</span><span class="brand">by <a href="https://saizul.com/" target="_blank" rel="noopener">Saizul Amin</a></span></div>
<h1>AI Supplier Quotation Comparison</h1>
<p class="lead">Paste two to five supplier quotes the way they arrive: neat, messy, in English or Bangla. AI reads them, code checks every number against the text, brings units together, adds VAT and delivery, finds wrong sums and missing items, and ranks the offers with your weights.</p>
<p class="bn">কোটেশনগুলো যেমন আছে তেমনই দিন। মোট খরচ, ভুল হিসাব, বাদ পড়া পণ্য আর প্রতিটি সাপ্লায়ারের জন্য মেসেজের খসড়া পাবেন।</p>
<div class="fict"><b>Drafts only, nothing is sent.</b> The sample suppliers and prices are fictional. Please do not paste confidential offers into this public demo: the text goes to a free AI service.</div>
<div class="flow"><span>2 to 5 quotes</span><i>→</i><span class="ai">SW1 · Read the quotes (AI) + check numbers (code)</span><i>→</i><span>SW2 · Units, totals, errors, ranking (code)</span><i>→</i><span class="ai">SW3 · Note and messages (AI words, code facts)</span><i>→</i><span>A person decides</span></div>
<div class="grid">
<div class="glass panel">
<label>Samples</label><div class="samples" id="samples"></div>
<label for="need">What you need, one item per line</label><textarea id="need" maxlength="1200" placeholder="20 pcs office chair, mesh back"></textarea>
<div id="quotes"></div>
<div class="btns" style="margin-top:10px"><button class="sm" id="add">Add a quote</button></div>
<div class="row2"><div><label for="deadline">Needed within (days)</label><input id="deadline" type="number" min="1" max="730" value="14"></div>
<div><label for="today">Compare on date</label><input id="today" type="date"></div></div>
<div class="row2"><div><label for="base">Compare in</label><select id="base"><option>BDT</option><option>USD</option><option>EUR</option><option>GBP</option><option>INR</option></select></div>
<div><label for="rates">Your exchange rate</label><input id="rates" maxlength="60" placeholder="USD 122.5"></div></div>
<div class="hint">The workflow never looks up or guesses a rate. Sample rates are examples.</div>
<label>What matters to you (weights)</label>
<div class="row4"><div><label for="w1">Price</label><input id="w1" type="number" min="0" max="100" value="50"></div><div><label for="w2">Delivery</label><input id="w2" type="number" min="0" max="100" value="20"></div><div><label for="w3">Payment</label><input id="w3" type="number" min="0" max="100" value="15"></div><div><label for="w4">Complete</label><input id="w4" type="number" min="0" max="100" value="15"></div></div>
<div class="btns"><button id="go" class="primary">Compare the quotes</button><button id="clear">Clear</button></div>
</div>
<div id="out"><div class="glass empty"><b>The comparison appears here</b>Pick a sample or paste your own quotes, then press Compare the quotes.</div></div>
</div>
__FOOT__
</div>"""

JS = r"""
const API = '__API__';
const SAMPLES = __SAMPLES__;
const Qs = [];
const drawQ = () => { $('#quotes').innerHTML = Qs.map((q, i) => '<div class="q"><div class="hd"><label for="q' + i + '">Quote ' + (i + 1) + '</label>' + (Qs.length > 2 ? '<button class="sm" data-x="' + i + '">Remove</button>' : '') + '</div><textarea id="q' + i + '" data-i="' + i + '" maxlength="1500" placeholder="Paste the text of one supplier">' + esc(q) + '</textarea></div>').join('');
  document.querySelectorAll('#quotes textarea').forEach(t => t.oninput = () => { Qs[+t.dataset.i] = t.value; }); document.querySelectorAll('#quotes button').forEach(b => b.onclick = () => { Qs.splice(+b.dataset.x, 1); drawQ(); }); $('#add').style.display = Qs.length >= 5 ? 'none' : ''; };
const load = i => { const s = SAMPLES[i]; $('#need').value = s.need; Qs.splice(0, Qs.length, ...s.quotes); $('#rates').value = s.rates; $('#deadline').value = s.deadline; $('#today').value = s.today; $('#base').value = 'BDT'; drawQ(); };
$('#samples').innerHTML = SAMPLES.map((s, i) => '<button class="sm" data-i="' + i + '">' + esc(s.label) + '</button>').join('');
document.querySelectorAll('#samples button').forEach(b => b.onclick = () => load(+b.dataset.i));
$('#add').onclick = () => { if (Qs.length < 5) { Qs.push(''); drawQ(); } };
$('#clear').onclick = () => { $('#need').value = ''; $('#rates').value = ''; $('#today').value = new Date().toISOString().slice(0, 10); Qs.splice(0, Qs.length, '', ''); drawQ(); };
load(0);
$('#go').onclick = async () => {
  const btn = $('#go'); btn.disabled = true; btn.textContent = 'Working…';
  const timer = runSteps(['Taking phone numbers and emails out', 'SW1 · Reading the quotes', 'SW1 · Checking every number in the text', 'SW2 · Units, VAT, delivery, totals', 'SW2 · Ranking with your weights', 'SW3 · Writing the note and the messages']);
  try { const j = await callApi(API, { need: $('#need').value, quotes: Qs.filter(q => q.trim()), rates: $('#rates').value, base: $('#base').value, deadline: $('#deadline').value, today: $('#today').value, w_price: $('#w1').value, w_delivery: $('#w2').value, w_payment: $('#w3').value, w_complete: $('#w4').value }); clearInterval(timer); render(j.result); }
  catch (e) { clearInterval(timer); $('#out').innerHTML = '<div class="err">' + esc(e.message) + '</div>'; }
  btn.disabled = false; btn.textContent = 'Compare the quotes';
};
const nf = v => (Math.round(v * 100) / 100).toLocaleString('en-IN', { maximumFractionDigits: 2 });
const LV = { high: ['Fix first', 'neg'], mid: ['Ask', 'mix'], low: ['Note', 'neu'], info: ['Converted', 'pos'] };
const PC = [['price', 'Price', '#0a84ff'], ['delivery', 'Delivery', '#30b0c7'], ['payment', 'Payment', '#5e5ce6'], ['complete', 'Complete', '#34a853']];
function render(r){
  const S = r.suppliers, B = r.base, w = S.find(s => s.id === r.winner), M = v => v === null || v === undefined ? '-' : B + ' ' + nf(v); let h = '';
  if (arr(r.fallbacks).length) h += '<div class="fb"><b>Rule-based fallback used.</b> ' + esc(r.fallbacks.join(' · ')) + '</div>';
  h += w ? '<div class="win" id="win"><small>SUGGESTED, A PERSON DECIDES</small><b>' + esc(w.supplier) + '</b><span>' + esc([M(w.total_base) + ' landed total', w.days !== null ? w.days + ' days' : '', w.adv !== null ? (w.adv ? w.adv + '% advance' : 'no advance') : '', 'score ' + w.score].filter(Boolean).join(' · ')) + (r.close ? '<br>The first two are very close.' : '') + '</span></div>' : '<div class="win wait" id="win"><small>NO SUGGESTION YET</small><b>Fix the open points first</b><span>See the checks below.</span></div>';
  h += '<div class="card" id="table"><h3>Side by side <small>unit prices in ' + esc(B) + ', best price marked</small></h3><div class="tbl"><table><tr><th>Item</th>' + S.map(s => '<th class="n"><span class="rk">' + (s.rank ? 'RANK ' + s.rank : 'NOT RANKED') + '</span>' + esc(s.supplier) + '</th>').join('') + '</tr>' +
    r.needs.map((n, i) => { const p = S.map(s => s.rows[i].missing ? null : s.rows[i].price_base), ok = p.filter(x => x !== null), mn = Math.min(...ok); return '<tr><td>' + esc(n.name) + '<br><span class="small muted">' + nf(n.qty) + ' ' + esc(n.unit) + '</span></td>' + S.map((s, k) => { const c = s.rows[i]; return c.missing ? '<td class="n miss">' + (c.unit_problem ? 'unit unclear' : 'missing') + '</td>' : '<td class="n' + (ok.length > 1 && p[k] === mn ? ' best' : '') + '">' + (p[k] === null ? esc(s.cur) + ' ' + nf(c.price) : nf(p[k])) + (c.short ? '<br><span class="small" style="color:#a8262b">only ' + nf(c.qty) + '</span>' : '') + '</td>'; }).join('') + '</tr>'; }).join('') +
    [['Goods', s => s.goods], ['Discount', s => -s.disc], ['VAT', s => s.vat], ['Delivery and other', s => (s.fee || 0) + s.other.reduce((a, o) => a + o.amount, 0)]].map(([l, f]) => '<tr><td>' + l + '</td>' + S.map(s => '<td class="n">' + (s.rate ? nf((f(s) || 0) * s.rate) : '-') + (l === 'VAT' && s.vat_mode !== 'extra' ? '<br><span class="small muted">' + esc(s.vat_mode) + '</span>' : l === 'VAT' && s.vat_pct ? '<br><span class="small muted">' + s.vat_pct + '%</span>' : '') + '</td>').join('') + '</tr>').join('') +
    '<tr class="tot"><td>Landed total</td>' + S.map(s => '<td class="n">' + (s.total_base === null ? '-' : nf(s.total_base)) + '</td>').join('') + '</tr>' + (S.some(s => s.fill) ? '<tr><td>Added for the score<br><span class="small muted">missing goods at the highest other price</span></td>' + S.map(s => '<td class="n">' + (s.fill ? nf(s.fill) : '-') + '</td>').join('') + '</tr>' : '') +
    [['Delivery', s => s.days === null ? 'not written' : s.days + ' days' + (s.working ? ' (' + s.days_n + ' working)' : '')], ['Advance', s => s.adv === null ? 'not written' : s.adv + '%' + (s.credit ? ', ' + s.credit + ' days credit' : '')], ['Valid until', s => s.valid ? s.valid + (s.expired ? ' (expired)' : '') : 'not clear']].map(([l, f]) => '<tr><td>' + l + '</td>' + S.map(s => '<td class="n">' + esc(f(s)) + '</td>').join('') + '</tr>').join('') + '</table></div><div class="btns" style="margin-top:12px"><button class="sm" id="cs">Copy for Excel or Sheets</button></div></div>';
  const W = r.weights, ws = W.price + W.delivery + W.payment + W.complete, rk = S.filter(s => s.rank);
  if (rk.length) h += '<div class="card" id="score"><h3>Weighted score <small>out of 100</small></h3><div class="bars">' + rk.map(s => '<span>' + esc(s.supplier) + '</span><span class="t">' + PC.map(([k, l, c]) => '<i title="' + l + '" style="width:' + s.scores[k] * W[k] / ws + '%;background:' + c + '"></i>').join('') + '</span><b>' + s.score + '</b>').join('') + '</div><div class="lg">' + PC.map(([k, l, c]) => '<span><i style="background:' + c + '"></i>' + l + ' ' + Math.round(100 * W[k] / ws) + '%</span>').join('') + '</div></div>';
  h += '<div id="checks">' + S.map(s => '<div class="card"><h3>' + esc(s.supplier) + ' <small>what the checks found</small></h3>' + (s.flags.length ? s.flags.slice().sort((a, b) => ['high', 'mid', 'low', 'info'].indexOf(a.level) - ['high', 'mid', 'low', 'info'].indexOf(b.level)).map(f => '<div class="fl"><span class="chip ' + LV[f.level][1] + '">' + LV[f.level][0] + '</span><span>' + esc(f.text) + '</span></div>').join('') : '<p class="small muted">Nothing found. Items, sums, VAT, delivery and dates are all clear.</p>') + '</div>').join('') + '</div>';
  h += '<div class="card" id="note"><div class="hd"><h3>Recommendation note</h3><button class="sm" id="cn">Copy note</button></div><div class="msg">' + esc(r.note) + '</div></div><div class="two" id="msgs">' + r.messages.map((m, i) => '<div class="card"><div class="hd"><h3>Draft: ' + esc(m.supplier) + '</h3><button class="sm" data-m="' + i + '">Copy</button></div><div class="msg">' + esc(m.text) + '</div></div>').join('') + '</div>';
  h += '<p class="small muted">Engine: ' + esc(arr(r.models).join(', ') || 'rules only') + ' · processed in ' + esc(r.seconds) + ' s' + (r.removed_ai_numbers ? ' · ' + r.removed_ai_numbers + ' AI value(s) removed because they are not in the quote' : '') + (r.guarded ? ' · ' + r.guarded + ' AI sentence(s) replaced by the guard' : '') + '.</p>';
  $('#out').innerHTML = h; $('#cs').onclick = e => copyText(r.sheet, e.target); $('#cn').onclick = e => copyText(r.note, e.target); document.querySelectorAll('#msgs button').forEach(b => b.onclick = e => copyText(r.messages[+b.dataset.m].text, e.target));
}
"""


def page_html(api=API, repo=REPO):
    return page("AI Supplier Quotation Comparison · live n8n demo · Saizul Amin",
                "Live n8n demo: compare 2 to 5 supplier quotes in English or Bangla. AI reads them, code checks the numbers, adds VAT and delivery, finds errors and ranks the offers.",
                EXTRA_CSS, BODY, JS.replace("__API__", api).replace("__SAMPLES__", _json.dumps(SAMPLES, ensure_ascii=False)), repo)
