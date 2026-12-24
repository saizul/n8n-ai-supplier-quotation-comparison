# AI Supplier Quotation Comparison

Connected n8n workflows compare two to five supplier quotations that arrive as plain text, neat or messy, in English or Bangla. AI reads the items, prices, VAT, delivery and payment terms. Code checks that every number is really written in that quote, converts dozens, boxes and prices per 100 pieces to the unit you need, and calculates the landed total. It finds wrong sums, missing items, a different specification, a short quantity and expired offers, then ranks the suppliers with your own weights. You get a side by side table, a recommendation note and one draft message per supplier. Nothing is sent, and the sample suppliers and prices are fictional.

**Live web UI:** https://n8n.saizul.com/webhook/quotation-comparison  
**n8n form version:** https://n8n.saizul.com/form/demo-quotation-comparison  
**Case study:** https://saizul.com/project/?id=ai-quotation-comparison

![Side by side comparison with landed totals: the office setup sample with one Bangla quote (fictional suppliers)](screenshots/ui-table.webp)

> **Note:** This public demo runs on free AI models (Groq gpt-oss and OpenRouter free models), so accuracy is limited. With paid, better models the output is much better.
>
> **নোট:** এই ডেমোতে ফ্রি AI মডেল ব্যবহার করা হয়েছে, তাই নির্ভুলতা সীমিত। পেইড ও উন্নত মডেল ব্যবহার করলে আউটপুট অনেক ভালো হবে।

## The problem

Supplier quotes never have the same shape. One is priced per box, another per piece, the third is a chat message without VAT and with one item left out. Before anyone can compare them, someone has to retype everything into a sheet, convert the units, add VAT and delivery and notice that a total does not match its own lines. The lowest number at the bottom of the page is often the quote with a missing item. A general chatbot can summarise the quotes, but it can also misread a price or add up wrongly without saying so.

## Architecture

```mermaid
flowchart LR
  S0["Needs and quotes in<br/><small>2 to 5 quotes · English · Bangla</small>"]
  S1["Privacy + rate limit<br/><small>phone, email, links cut out before AI</small>"]
  S2["SW1 · Read the quotes<br/><small>AI fills one strict JSON shape</small>"]
  S3["Check every number<br/><small>code · is it written near the item?</small>"]
  S4["SW2 · Units and totals<br/><small>code · box, dozen, VAT, delivery, your rate</small>"]
  S5["Checks and ranking<br/><small>code · sums, gaps, expiry, weights</small>"]
  S6["SW3 · Wording<br/><small>AI · reasoning, opening, closing</small>"]
  S7["Insert facts + guard<br/><small>code · figures and exact questions</small>"]
  S8["Drafts ready<br/><small>table · note · message per supplier</small>"]
  S0 --> S1
  S1 --> S2
  S2 --> S3
  S3 --> S4
  S4 --> S5
  S5 --> S6
  S6 --> S7
  S7 --> S8
  classDef ai fill:#eef0ff,stroke:#5e5ce6
  class S2 ai
  class S6 ai
```

| Entry point | URL | Returns |
|---|---|---|
| Custom web UI | `GET /webhook/quotation-comparison` | HTML page (`ui/index.html`), served by a Respond to Webhook node |
| JSON API | `POST /webhook/quotation-comparison-api` | JSON used by the web UI (CORS enabled, errors returned as `{ok:false,error}`) |
| n8n form | `/form/demo-quotation-comparison` | Server-rendered result page (separate small workflow that calls the main one) |

### Example API call

```bash
curl -s -X POST https://n8n.saizul.com/webhook/quotation-comparison-api -H 'Content-Type: application/json' \
  -d '{"need":"20 pcs office chair\n50 ream A4 paper","quotes":["Alpha Co\nchair 20 pcs x 5,200 = 104,000\nA4 paper 520 per ream\nVAT 5% extra, delivery 7 days","Beta Co\nchair 4,950 each, A4 paper 2,450 per box (5 reams in a box)\nVAT included, delivery 10 days"],"deadline":14,"w_price":50}'
```

## Workflows (5)

| File | Workflow | What it does |
|---|---|---|
| `workflows/sub1-read.json` | CS-QC · Quotation comparison · 1 Read the quotes (AI) + check every number (code) | The free LLM copies items, quantities, units, prices, VAT, delivery, payment terms and totals from each quote into one strict JSON shape. Code then checks the words and the numbers against the original text, close to the item they belong to. A value that is not written there is removed and reported. A second reading with rules in code runs next to the AI and takes over, with a label, when both free models are busy. |
| `workflows/sub2-compare.json` | CS-QC · Quotation comparison · 2 Units, landed total, checks and ranking (code only) | Code only. Brings prices per dozen, box, 100 pieces, kg or gram to the needed unit, uses only the exchange rate you typed, and calculates goods, discount, VAT, delivery and other charges. It checks quantity x price, the stated total, missing items, specification, short quantity, validity and your deadline, and ranks the offers by price, delivery, payment terms and completeness with your weights. |
| `workflows/sub3-drafts.json` | CS-QC · Quotation comparison · 3 Note and supplier messages (AI words, code facts) | The free LLM writes a short reasoning and a polite opening and closing in the language of each supplier. A guard in code replaces sentences with digits, prices, supplier names, promises of an order or hints about other offers. Code inserts the figures, the exact questions and the items where a better price is worth asking for, and builds a table that pastes into Excel or Google Sheets. |
| `workflows/main.json` | CASE · AI Supplier Quotation Comparison (public demo · main) | Serves the custom web UI (GET) and its JSON API (POST), and is also called by the form entry workflow. It reads the list of needed items with quantity and unit, splits the quotes, takes phone numbers, emails and links out of the text before any AI call, reads your exchange rates, weights and deadline, applies an hourly and daily rate limit and a size limit, and reports any failed step as a friendly error. |
| `workflows/form-entry.json` | CS-QC · Quotation comparison · Form entry (public n8n form) | A small public n8n form workflow that sends the needs and the quotes to the main workflow and shows the result page. It is separate because n8n does not allow a Form Trigger and Respond to Webhook nodes in one workflow. |

## What code decides (not the AI)

| Step | Rule in code |
|---|---|
| Privacy | Phone numbers, emails and links are cut out of the quotes before any AI call |
| Numbers | A price, quantity, total, rate or charge from the AI must be written in that quote, item numbers close to their item and terms with their own unit (50% advance, 7 days); otherwise it is removed and reported |
| Second reading | Rules read the same text; a different price is shown as a point to check |
| Units | Piece, dozen, pair, 100 pcs, box or carton with a written pack size, kg, gram, ton, litre, metre, foot; an unclear box is not compared |
| Currency | Only the exchange rate typed by the user; without a rate the quote is not ranked |
| Landed total | Goods for the needed quantity - discount + VAT + delivery + other charges; VAT that is not mentioned is flagged, not guessed |
| Sums | Quantity x price against each line total, and the stated total against the lines of the quote |
| Gaps | Missing item, short quantity, different specification (gsm, ft, inch, watt, mm ...), late delivery, expired validity |
| Score | Weighted price, delivery, payment terms and completeness; missing goods are added at the highest price of the other suppliers, for the score only |
| Suggestion | The best score among quotes that are still valid; less than 3 points apart is called a tie |
| Text guard | AI sentences with digits, prices, supplier names, promises of an order or hints about other offers are replaced |

The suppliers and prices in the samples are **fictional**, and no message is sent to anyone.

### Workflow diagrams (rendered from the workflow JSON)

**Main workflow, diagram rendered from the workflow JSON: web UI and JSON API entry points, privacy step, rate limit and three sub-workflow calls**

![Main workflow, diagram rendered from the workflow JSON: web UI and JSON API entry points, privacy step, rate limit and three sub-workflow calls](screenshots/wf-main.webp)

**Sub-workflow 1, diagram rendered from the workflow JSON: AI reads the quotes, code checks every number against the text**

![Sub-workflow 1, diagram rendered from the workflow JSON: AI reads the quotes, code checks every number against the text](screenshots/wf-sub1-read.webp)

**Sub-workflow 2, diagram rendered from the workflow JSON: code converts units, calculates totals, runs the checks and ranks**

![Sub-workflow 2, diagram rendered from the workflow JSON: code converts units, calculates totals, runs the checks and ranks](screenshots/wf-sub2-compare.webp)

**Sub-workflow 3, diagram rendered from the workflow JSON: AI writes the wording, code inserts the facts**

![Sub-workflow 3, diagram rendered from the workflow JSON: AI writes the wording, code inserts the facts](screenshots/wf-sub3-drafts.webp)

**Form entry workflow, diagram rendered from the workflow JSON: public n8n form that calls the main pipeline**

![Form entry workflow, diagram rendered from the workflow JSON: public n8n form that calls the main pipeline](screenshots/wf-form.webp)

### More screenshots

**What the checks found: a total that does not match its own lines, a missing item and a converted box price**

![What the checks found: a total that does not match its own lines, a missing item and a converted box price](screenshots/ui-checks.webp)

**Packaging sample with one quote in USD, compared at the exchange rate the user typed**

![Packaging sample with one quote in USD, compared at the exchange rate the user typed](screenshots/ui-usd.webp)

**Electrical goods sample: the best score belongs to an expired quote, so the next valid offer is suggested**

![Electrical goods sample: the best score belongs to an expired quote, so the next valid offer is suggested](screenshots/ui-expired.webp)

**Recommendation note with figures from code**

![Recommendation note with figures from code](screenshots/ui-note.webp)

**Draft messages for each supplier with exact questions, in Bangla for the Bangla quote**

![Draft messages for each supplier with exact questions, in Bangla for the Bangla quote](screenshots/ui-messages.webp)

**Custom web UI served by the n8n workflow itself, with needs, quotes, exchange rate and weights**

![Custom web UI served by the n8n workflow itself, with needs, quotes, exchange rate and weights](screenshots/ui-input.webp)

## Try the demo

1. Open the comparison and pick a sample: an office setup with one Bangla quote, packaging with one quote in USD, or electrical goods with a wrong sum and an expired offer. You can also paste your own cleaned quotes.
2. Set what matters to you with four weights, add a deadline and, for a foreign currency, the exchange rate you want to use. Then press Compare the quotes. In my test runs this took about 3 to 6 seconds with the main free model, and about half a minute when it was busy.
3. Read the table: unit prices in one unit and one currency, landed totals, and missing items marked in red.
4. Go through the checks for each supplier before you look at the ranking. A high score does not cancel an open point.
5. Copy the note, the table for Excel or Sheets, or the draft message for a supplier, and edit it before you send it yourself.

## What it changes

- Quotes in different units, languages and layouts end up in one table
- Wrong sums, missing items and expired offers are found before the order, not after it
- Totals and ranks are calculated in code, and a number that is not in the quote is thrown away
- Supplier messages ask exact questions and never reveal another offer
- In production: quotes from a mailbox or PDF files, the comparison saved in a sheet or ERP, and an approval step before any message goes out

## Run it on your own n8n

1. Create two credentials in n8n: **Groq** (free key from console.groq.com) and **OpenRouter** (free key from openrouter.ai). Only free models are used: Groq `openai/gpt-oss-120b` and `openai/gpt-oss-20b`, with OpenRouter `:free` NVIDIA Nemotron as the automatic fallback.
2. Import the JSON files from `workflows/` in this order:
   - `workflows/sub1-read.json` — CS-QC · Quotation comparison · 1 Read the quotes (AI) + check every number (code)
   - `workflows/sub2-compare.json` — CS-QC · Quotation comparison · 2 Units, landed total, checks and ranking (code only)
   - `workflows/sub3-drafts.json` — CS-QC · Quotation comparison · 3 Note and supplier messages (AI words, code facts)
   - `workflows/main.json` — CASE · AI Supplier Quotation Comparison (public demo · main)
   - `workflows/form-entry.json` — CS-QC · Quotation comparison · Form entry (public n8n form)
3. Open every HTTP Request node and select your Groq or OpenRouter credential (the files contain placeholders, never keys).
4. In the main workflow point each *Execute Workflow* node to the imported sub-workflow, and in the form entry point it to the main workflow (n8n gives imported workflows new ids).
5. In the *Serve the web UI* node change the `API` constant inside the HTML to your own `/webhook/quotation-comparison-api` address (or regenerate from `generator/`).
6. Publish the sub-workflows, then the main workflow and the form entry, and open `https://YOUR-N8N/webhook/quotation-comparison`.

Units and the small English and Bangla word list for the rule-based reading are in `UTIL_JS` and `READER_JS` in `generator/projects_n.py`. Rebuild with `SZ_OUT=out python3 projects_n.py`.

### Before you use it for real purchases

- Quotes are confidential. Check the data policy of the AI provider you connect, or use a model that runs on your own server.
- Read quotes from a mailbox or from PDF text instead of a web form, and keep the original file next to the result.
- Save the comparison and the decision in a sheet or your ERP, and let a person approve each message before it is sent.

Every public entry point has an hourly and daily rate limit and validates its input. Data of successful runs is not stored by the workflows.

## FAQ

**Does the AI calculate the totals?**  
No. The AI only reads the quotes and writes a few sentences. Code converts the units and calculates the discount, VAT, delivery, totals and scores.

**What happens when the AI misreads a price?**  
Every number has to be written in the quote, close to its item, otherwise it is removed and reported. A second reading with rules in code runs as well, and a different result is shown as a point to check. A misread that passes both is still possible, so look at the quote before you order.

**Can I compare quotes in different currencies?**  
Yes, with the exchange rate you type. The workflow never looks up or guesses a rate. Without a rate, the foreign quote is shown but not ranked.

**How is a supplier with a missing item ranked?**  
The missing goods are added at the highest price of the other suppliers, for the score only, and the amount is shown. This stops an incomplete quote from winning because it leaves something out.

**Are the messages sent to the suppliers?**  
No. They are drafts to copy and edit. They do not mention other suppliers or their prices.

**What happens when the free AI models are busy?**  
The workflow retries, then switches to a second free provider. If both fail, rules in code read the quotes and the result is labelled as a rule-based fallback.

## Built by

Saizul Amin — AI agent and automation developer, Dhaka, Bangladesh. Want this connected to your real systems? https://saizul.com/ai-automation-services/ · https://saizul.com/contact/

More live demos: https://saizul.com/ai-automation-projects/

License: MIT
