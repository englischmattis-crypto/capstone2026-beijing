# Project log – Capstone "Whose City Is It?" – Beijing, China

What was done, changed and tried, and why. Newest entries at the bottom of each section.
Course: LP Capstone Project, WS 2026, University of Vienna (Mina Karimi, Mariana Vallejo Velazquez).

## Repository contents

| File / folder | What it is |
|---|---|
| `beijing_perspectives_iteration.ipynb` | **The** LLM notebook: builds all 1,440 API calls, runs them (resumable), checks the results, exports the Moodle template. Only version – older versions were deleted (history is in Git). |
| `beijing_llm_descriptions.csv` | Raw LLM results, one row per call (prompt, response, settings, token usage, timestamp). Working file. |
| `beijing_llm_generated_descriptions.xlsx` | Moodle submission template filled from the CSV (one sheet per model). Rebuilt by the last notebook cell. |
| `city_llm_generated_descriptions.xlsx` | Empty template from Moodle (unchanged). |
| `beijing_llm_descriptions_sonar_500tokens_ARCHIVE.csv` | Sonar at 500 tokens (replaced 4 Nov), not used for the analysis. |
| `beijing_llm_descriptions_gpt_medium_500tokens_ARCHIVE.csv` | GPT-5.5 medium at 500 tokens (replaced 4 Nov), not used for the analysis. |
| `beijing_llm_descriptions_tokenlimit_ARCHIVE.csv` | Runs of 6 reasoning settings with too-small limits (29 Oct), not used for the analysis. |
| `beijing_llm_errors.csv` | Log of failed API calls (all were retried successfully). |
| `token_probe.csv` | Token probe (12 calls, 8,000 tokens) used to set the new limits. |
| `beijing_llm_descriptions_gemini_500tokens_ARCHIVE.csv` | First Gemini run at 500 tokens (320 calls). **Not used for the analysis** – kept to document why the token limit was raised. |
| `beijing_preprocessing.ipynb` | Cleaning of LLM answers and human texts → `preprocessed/` (raw files unchanged). |
| `preprocessed/` | Cleaned tables: 1,440 LLM answers, 80 human documents, summary tables. |
| `beijing_human_data_collection.ipynb` | Human data: websites, Chinese Wikipedia, Beijing Kids, study-abroad blogs (+ notes on Zhihu, Baidu Baike, Reddit). Tripadvisor was collected with the browser (see 2 Nov). |
| `Beijing descriptions/websites/` | Human narrative texts (6 English sources + Chinese Wikipedia + Baidu Baike). |
| `Beijing descriptions/blogs/` | Beijing Kids family profiles + study-abroad blogs (CSV + combined TXT). |
| `Beijing descriptions/forums/` | Zhihu answers (12, Chinese) and Tripadvisor forum (13 threads, 86 posts), each CSV + combined TXT. |
| `Beijing descriptions/sources_log.csv` | Every human source with URL, access date, size, collection method and status (incl. sources without access). |

## Experimental design (final)

Slide set 5 (Project Settings), slide 15 – confirmed with slide set 6 (Data Collection, 27 Oct):

| Model | Temperature | Reasoning effort | Settings | Calls (×5 reps ×16 perspectives) |
|---|---|---|---|---|
| GPT-5.5 | 0, 0.5, 1, 1.5 (with `reasoningEffort: "none"`) | none | 4 | 320 |
| GPT-5.5 | omitted (default 1) | low, medium, high, xhigh | 4 | 320 |
| Claude Opus 4.8 | omitted | low, medium, high, xhigh | 4 | 320 |
| Gemini 3.5 Flash | omitted | minimal, low, medium, high | 4 | 320 |
| Mistral Large 3 | omitted | omitted | 1 | 80 |
| Sonar Reasoning Pro | omitted | omitted | 1 | 80 |
| **Total** | | | **18** | **1,440** |

* `maxTokens`: 500 for all models, **1,500 for Gemini 3.5 Flash** (see 28 Oct). Raised after the token probe
  (29 Oct): Gemini low/medium/high 4,000, GPT-5.5 high/xhigh 3,000, Claude xhigh 2,500. Stored per row in the CSV.
* Prompt and the 16 perspectives exactly as in `perspectives_prompt.ipynb`; only `city_name = "Beijing, China"`.
* "Default" = parameter left out of the request, written as `"default"` in the Moodle template.

## Timeline

### 20 Oct – Setup
* u:ai API access (Client ID + secret, `X-Client-ID` / `X-Client-Secret` headers). Secret is never stored in a
  notebook: it is asked for at runtime with `getpass`; `.env` files are in `.gitignore`.

### 26 Oct – LLM notebook + human data
* Built the iteration notebook. First design was wrong: I mixed up "8 perspectives × 20" from the Vienna paper with
  our settings → corrected to 16 perspectives × 5 repetitions per unique setting (slide 15).
* Calls are saved **after every single call** to the CSV and skipped on re-run (resume after crash or when
  credits run out). Order = repetition by repetition, so an early stop doesn't leave some settings without data.
* Added export to the official Moodle template (`"default"` for omitted parameters).
* **GPT-5.5 temperature sweep: 320 calls on JupyterHub**, 11:32–12:35. All answers hit the 500-token limit –
  expected (the limit is a project rule). The u:ai credit display updates with a delay.
* Human data, 6 sources: Wikipedia, Wikivoyage, invest.beijing.gov.cn by script (sample codes adapted to
  Beijing). Wikitravel and Britannica block scripts, visitBeijing not reachable from the university server →
  copied manually in the browser and cleaned the same way the scripts do (menus, captions, infoboxes, footnotes
  removed). Method is logged per source in `sources_log.csv`.
* **Reddit dropped:** Reddit's developer policy requires an approved "Reddit for Researchers" application for
  academic use. A proposal was drafted, but there was no time for approval before the deadline. To discuss in class.
* Created this repository (`capstone-beijing`), first data commit.

### 27 Oct – GPT settings, server ban, local run, forums
* Settings confusion: the session recap said "decided to explore only temperature for GPT-5.5". It meant
  *temperature is varied only for GPT-5.5*, not *GPT-5.5 gets only temperature*. Slide 15 (8 GPT settings,
  640 calls) is the rule → GPT reasoning sweep (low/medium/high/xhigh) added: 14 → 18 settings, 1,120 → 1,440
  calls. The 320 temperature calls stay valid.
* Lecturers' advice: run the other models first, because GPT-5.5 is expensive and could use up the credits
  before the other models have data.
* JupyterHub: requests failed with 401, then **403 "IP permanently banned due to repeated authentication
  failures"**. The ban is on the shared JupyterHub IP (other users' failed logins), not my credentials.
  → Run moved to my laptop (VS Code). Added: stop after 5 failed calls in a row + clearer error messages.
* **Local run: Claude, Gemini, Mistral, Sonar – 800 calls, 20:42–23:05, no failed calls.**
* Forum data: Reddit blocked, Baidu Tieba needs a Chinese phone number, Douban flagged my IP after a few fast
  requests, Xiaohongshu/Weibo/Dianping behind logins. **Zhihu worked** (logged in, manual): 12 long answers,
  ~14,800 characters, usernames removed. Missing perspectives in the forum data: child, international student,
  religious residents. Limitation: forum users are not representative (younger, urban, online-active).
* Legal basis for blog/forum texts: EU text-and-data-mining exception for research (§42h UrhG) – only public
  pages, texts are not published, no usernames stored.

### 28 Oct – Quality check of the 1,120 results
* All 1,120 rows present (80 per setting), no duplicates, no empty responses, no errors. Excel export matches the CSV.
* **Problem: Gemini low / medium / high at 500 tokens.** All 240 answers are only ~15 words long and stop in the
  middle of a sentence (e.g. *"Living in Beijing as a single professional in my late twenties is a constant,
  exhilarating dance between the"*), but each used 496 completion tokens. The reasoning tokens count towards
  `maxTokens` and used up the budget. Gemini *minimal* was fine (~2,400 characters).
  → Slide 13: *"Gemini 3.5 Flash: first start with 500 tokens and if you got weird responses, you can set it to max
  1500 tokens."* → **All 4 Gemini settings re-run with 1,500 tokens** (also *minimal*, so all Gemini settings use
  the same limit). The 500-token run is kept as the ARCHIVE file.
* Claude *xhigh*: 11 of 80 answers are cut short (35–600 characters), mostly religious perspectives. Same cause,
  but 500 is the rule for Claude → kept, mention in limitations.
* Sonar: no `<think>` blocks, but citation markers like `[1]` in 70 of 80 answers → remove in preprocessing.
* Run order for the remaining 640 calls: **all Gemini first, then GPT-5.5 reasoning**. If the credits run out
  during GPT, the rest can be run next month without unbalancing the data.
* Cleanup: merged all notebook versions (`beijing_perspectives_iteration1`, `_v2`, `_comp`, the copy in the
  repo and the copy in `Downloads/beijing_run`) into this one notebook and moved everything into this repository.
  The `_comp` notebook was based on an older version (no auto-stop), so the newest code was used as the base.
* Fixed the human-data notebook: re-running it overwrote `sources_log.csv` and would have deleted the Zhihu entries.

* **More human sources (evening):**
  * **Chinese-language versions:** only where a *different writer community* is behind them. Chinese Wikipedia is not a
    translation (own structure: 文化大革命, city planning by dynasty, 北京中轴线, 胡同) and is mostly edited from Taiwan,
    Hong Kong, Macao and overseas (blocked in mainland China). **Baidu Baike** is the mainland counterpart (moderated,
    close to the official view). → Added both as a Chinese block next to the English core (zh Wikipedia via notebook
    cell 5c, Baidu Baike copied via browser, 31,299 characters). Chinese Wikivoyage/Wikitravel skipped (small, mostly
    translated). English stays the core because the LLMs are prompted in English.
  * **Airbnb reviews (idea from a classmate, Mexico City): not possible for Beijing.** Airbnb removed all mainland
    China listings in July 2022; Inside Airbnb has no Beijing dataset any more (only Hong Kong, Taipei). Older
    Beijing reviews were ~90% Chinese anyway.
  * Trip.com reviews: bot protection, manual only. Reuters: search page did not load in the automated browser; content
    is mostly politics/economy → low priority.
  * **Reddit:** will be collected by hand (copy & paste) instead of via the API.
  * **Perspective-specific blogs** (notebook section 5d): 34 *Beijing Kids* "Family/Teen Favorites" profiles
    (2017–2022, family/child/expat, incl. Chinese families) via the site's WordPress API, and 18 university
    study-abroad posts / exchange reports (2016–2025, international student, incl. WU Vienna and a Christian student).
    The browser route was not usable for saving long texts, so both are downloaded by the notebook (reproducible).
    Bias: well-off families (international schools), student blogs written for the home university.

### 28 Oct (night) – Gemini 1500 run + start of GPT reasoning sweep
* **Gemini at 1,500 tokens: 320/320 calls done**, but the limit is still not enough for higher reasoning efforts.
  Answers < 600 characters: minimal 0/80, low 15/80, **medium 74/80, high 78/80** (all used ~1,496 completion tokens).
  minimal answers are complete (~3,500 characters, ~720 tokens); low answers are long but stop mid-sentence.
  → 1,500 is the slide maximum, so this cannot be fixed within the rules → ask the lecturers.
* **GPT-5.5 reasoning sweep:** low 16 + medium 16 calls fine (cut at 500 tokens like the temperature runs).
  **high:** 9 of 16 succeeded but are short (46–1,326 characters); 7 failed. **xhigh:** every call failed.
  Error each time: HTTP 500, `internalErrorCode 605` "Chat invocation failed". Not a credit problem (low/medium in
  between worked): most likely the reasoning uses all 500 tokens, no visible text is left, and u:ai returns an error.
  The auto-stop ended the run after 5 failures in a row. Not re-run (each attempt may still cost tokens).

### 29 Oct – Token probe and new limits
* Lecturers: the token limit **may be raised where necessary**; incomplete last sentences are truncated (last
  preprocessing step).
* Token probe (notebook 6b, `token_probe.csv`): 2 calls per setting with 8,000 tokens. All answers complete.
  Highest use: Gemini low 1,745 / medium 3,038 / high 3,111; GPT-5.5 high 2,289 / xhigh 2,045; Claude xhigh 1,760.
  GPT needs ~400–950 reasoning tokens → at 500 nothing is left for the answer (explains the 605 errors).
* **New limits (`TOKEN_OVERRIDES`, ≈ max use + 30 %):** Gemini low/medium/high **4,000**, GPT-5.5 high/xhigh
  **3,000**, Claude xhigh **2,500**. All other settings unchanged (500; Gemini minimal 1,500).
* Old rows of these settings (329: Gemini 3×80, Claude xhigh 80, GPT high 9) moved to
  `beijing_llm_descriptions_tokenlimit_ARCHIVE.csv`. Remaining: 608 calls (Gemini 240 → Claude 80 → GPT 288).
* **Limitation:** with the higher limit these settings write their full answer (GPT ~6–7k characters, Gemini
  ~3–4k, Claude ~4k), while 500-token settings are cut at ~2.3k characters → answer length is not comparable across
  settings. To consider in the analysis (e.g. length-normalised measures).

### 29 Oct (morning) – Re-run stopped: u:ai cost limit
* 189 of 608 calls done (Gemini low/medium/high reps 1–4 at 4,000 tokens): **0 answers < 600 characters**, median
  3,200–3,700 characters, 188/189 end with a full sentence (1 high answer reached 3,996 tokens). → new limit works.
* Then HTTP 403 `internalErrorCode 201` "Cost limit reached" → account budget used up; auto-stop after 5 failures.
* **Remaining: 419 calls** (Gemini 51, Claude xhigh 80, GPT-5.5 288). Continue with section 7 when budget is available
  again (reset or extra credits from the lecturers). Results CSV: 1,021 rows.

### 29 Oct – Preprocessing (`beijing_preprocessing.ipynb` → `preprocessed/`)
* Raw files unchanged; outputs: `llm_descriptions_clean.csv` (1,021 answers), `human_texts_clean.csv` (67 documents),
  two summary CSVs.
* LLM answers: Sonar citation markers `[3]` removed (70/80 answers, also cut-off `[3` at the end); markdown
  (`**bold**`, `*italic*`, headings) removed; **Gemini writes LaTeX formulas in 91 of 269 answers (34 %)** (e.g. a
  commute-time equation; minimal 15 %, low/medium/high 39–47 %) → removed, kept as flag `had_formula`; LaTeX Pinyin
  (`Y\acute{\imath}h\acute{e}yuán`) converted to Yíhéyuán. Chinese place names in English answers kept.
* Flags: `hit_token_limit` (673), `ends_complete` (724 answers end mid-sentence → truncation is the last step,
  switched off, preview: median 84 characters would be cut).
* **Sonar:** 76/80 answers end mid-sentence although the reported tokens (224–454) are below 500 → hidden reasoning
  tokens not shown in `completionTokens`. Open question.
* Human texts: Wikivoyage `[edit | edit source]` leftovers removed and split lines rejoined; Wikipedia reference
  sections cut; phone numbers, e-mails, URLs removed. One row per document (Zhihu answer, Beijing Kids profile, blog
  post). Total: 84,302 English words + 58,271 Chinese characters.

### 1 Nov – New monthly credit (20 EUR) + spending guard
* u:ai shows no balance for API use → estimate it ourselves. Estimated EUR per 1M tokens per model = typical
  list-price ratios, calibrated so that all logged October calls (1,682 + 12 probe) = 20 EUR (the full October
  credit, used only for this project). Rough estimate; real u:ai prices unknown.
* Notebook section 3: `PRICE_EUR_PER_M`, `BUDGET_EUR = 15` (5 EUR reserve). Section 7 prints the running estimate
  and stops at the budget; it counts all calls saved this month, so it works across several runs.
* Estimate for the remaining 419 calls: Gemini 51 ≈ 0.6 EUR, Claude xhigh 80 ≈ 7.1 EUR, GPT 288 ≈ 7.9 EUR
  (≈ 15.6 EUR) → with the 15 EUR cap the last ~15 GPT xhigh calls would be left. Order: Gemini → Claude → GPT.
  Sonar test/re-run only if budget is left.

### 1 Nov – LLM data collection complete (1,440 / 1,440)
* All 419 remaining calls done: 1,440 answers, 18 settings × 16 perspectives × 5 repetitions, no duplicates, no empty
  answers, no failed calls left. Estimated spend 15.29 EUR (Gemini 0.61, Claude 6.64, GPT 8.04) + unknown cost of
  retried GPT xhigh attempts.
* GPT xhigh: occasional HTTP 500 (605) on the first attempt, the retry always worked; 10/80 answers hit the 3,000
  limit (shorter, ~1,800–4,400 characters). GPT medium (500 tokens): 4/80 answers < 600 characters (min 163).
* **Length differs strongly by token limit:** median words GPT high 1,156 / xhigh 1,015 vs ~390 at 500 tokens;
  Claude xhigh 732 vs ~240; Gemini 510–590. → analysis must account for text length.
* Gemini LaTeX formulas: 109 of 320 answers (34 %). 857 of 1,440 answers end mid-sentence (truncation = last step).
* Excel export (section 9) re-run: 640 / 320 / 320 / 80 / 80 rows. Preprocessing re-run on all 1,440 answers.

### 2 Nov – Session recap check, Tripadvisor forum
* Checked the session recap (27 Oct) against the project: number of sources, perspective-style search, maxTokens
  per row, high/xhigh last with higher limits, description counts (1,440) and the 5-slide structure all match.
  Gaps: Reddit (3–4 forums wanted), Tripadvisor not tried yet, failed sources not in `sources_log.csv`.
* **Tripadvisor Beijing Travel Forum added** (automated browser, Chrome): titles of 619 topics screened with
  perspective keywords, 13 threads kept (elderly 3, child 2, vegetarian 2, family, family/teen, disability,
  Catholic family, halal/mosque, solo female). 86 posts, ~5,300 words → `forums/tripadvisor_posts.csv` +
  `forums/beijing_tripadvisor.txt`. Removed: usernames, moderator/closed-topic notes, one-line thank-you posts,
  an inline tracking script. Content is mostly practical travel advice (tourist view), not residents.
* Reddit: blocked for the automated browser as well (site not allowed) → manual collection by me.
* Rule for `sources_log.csv`: a source is logged as "no access" only if the automated **and** the manual attempt
  failed. Logged now: Airbnb (no Beijing data exists at all). Douban, Tieba, Xiaohongshu, Trip.com: automated
  failed, manual attempt followed (see below).
* Preprocessing notebook: Tripadvisor added (one document per thread) → 80 human documents, 89,619 English words,
  58,292 Chinese characters. Slides 2 and 4 updated.
* Baidu Tieba: manual attempt failed too (login via app QR code or Baidu account, registration only with a
  Chinese phone number, +49 not accepted) → logged as "no access".
* Douban (manual, 2 Nov): groups and posts are readable without login (only replying needs an account) → not
  "no access". But the groups found with 北京生活 are mostly dating ads, rentals and ads, little first-person
  content. Next: search the 讨论 tab (北漂 感受/经历, 在北京生活 体验) and collect slowly via browser.
* Xiaohongshu: manual attempt failed too (search and notes need login, phone login fixed to +86, otherwise QR code
  via Xiaohongshu/WeChat app) → logged as "no access".

### 3 Nov – Slide set 7 (reproducibility) applied
* README rewritten with the essentials from slide 10: overview (author, contact, status), files and main columns,
  short methods, run order, requirements, licence and usage note, related sources. Added `requirements.txt`.
* Repository stays private: human texts are third-party content, used for research only (§42h UrhG). No open
  licence, DOI or public repository for now (only needed if the data is published).

### 3 Nov – Lecturers' decision: no translation
* In class: texts in other languages are **not translated** into English, because place names can get changed in
  the translation. Instead, an **LLM extracts the place names from the text in its original language** (Chinese
  Wikipedia, Baidu Baike, Zhihu, later Douban). This closes the open question "translation vs. multilingual
  embeddings" for the place name extraction.
* Idea for the normalisation step: let the extraction return the original name (e.g. 故宫) and match it to the
  English name via geocoding (same OSM object / coordinates), not via a text translation.

### 3 Nov – Check of GPT-5.5 medium: re-run planned
* Check of the 80 GPT-5.5 medium answers (500 tokens): all 80 use exactly 500 completion tokens, but hidden
  reasoning takes a varying share of them. Visible answer length: median 313 words (low: 365, temperature
  settings: ~387), minimum 26 words. Distribution: 45 answers 300–353 words, 25 answers 150–300, 8 answers
  50–150, 2 answers under 50 (worst: p13 high-income resident, rep 2, 26 words, ends mid-sentence).
* Content of the existing answers is fine (no duplicates, concrete places), but the length is not comparable
  with the other settings, and some answers are too thin for place name extraction.
* Decision: **re-run all 80 medium calls with a higher limit, 1,000 or 1,500 tokens** (not decided yet). All 80,
  not only the short ones, so there is one token limit per setting.
* Notes for choosing the limit: in the token probe (29 Oct) GPT-5.5 high used ~380–950 reasoning tokens +
  ~1,300–1,600 visible tokens. Medium reasons less, so 1,000 should be enough that no answer gets starved, but most
  answers will still hit the limit. With 1,500 more answers may end on their own. Either way the answers stay
  longer than at 500 tokens → mention it in the length-normalisation question.
* Old 500-token medium answers: move to an archive CSV before the re-run (like the Gemini 500-token run).

### 4 Nov – GPT-5.5 medium re-run set up (1,000 tokens)
* Limit chosen: **1,000 tokens** (`TOKEN_OVERRIDES`). Reasons: (1) ~500 tokens for reasoning + ~500 for the visible
  text → answer length close to the other 500-token GPT settings (low, temperature sweep); (2) budget: estimated
  November spend 15.29 EUR, 80 calls at 1,000 ≈ 1.64 EUR (upper bound) → fits under `BUDGET_EUR = 17`; 1,500 would
  be ≈ 2.43 EUR and exceed it.
* 80 old 500-token medium rows moved to `beijing_llm_descriptions_gpt_medium_500tokens_ARCHIVE.csv`; main CSV now
  1,360 rows. `MODEL_FILTER = ["gpt-5.5"]` → only the 80 medium calls are open (checked without API calls).
* After the run: check for starved answers (< 150 words); re-run preprocessing and Excel export (section 9).

### 4 Nov – Class notes (session 3 Nov, no written feedback) + slide sets 7/8
* **Truncation:** ambivalent. Generally valid, since a cut-off sentence does not carry complete information, but
  ideally decided per output. Plan: extract places from the full text and store each mention's character position
  → flag mentions that lie only in the incomplete last sentence (`in_cut_tail`). Then both variants (with / without
  tail) can be compared later without extra API calls.
* **No translation** (confirmed): risk that translated place names can no longer be recognised/geocoded.
* **Place name extraction: use an LLM** (recommended in slide set 8; spaCy/GLiNER/Geoparser are alternatives).
  Chinese texts are processed in the original language.
* Slide set 8 workflow: extraction → cleaning/normalisation (same place, different names; exclude "Beijing"/"China")
  → Nominatim geocoding ("<place>, Beijing, China", 1 req/s, validate) → spatial filter (inside Beijing) → KDE
  (weight = all mentions incl. repeats, summed over the 5 repetitions; one map per model × setting × perspective).
  Mandatory: A) GPT temperatures 4 × 16 = 64 maps, B) GPT/Claude/Gemini medium 3 × 16 = 48 maps, + human texts.
  Named entities (people, institutions, culture, traditions, everyday life; no places) with GPT-5.5 → CSV → Jaccard.
* Cost estimate for extraction (all 1,440 LLM answers + 80 human docs, ~1.2M input tokens): GPT-5.5 ≈ 8–13 EUR,
  Gemini Flash ≈ 2–3 EUR. Only the mandatory subset (560 answers + human) ≈ 40 % of that.

### 4 Nov – Plan for November
* This month's credit only for: (1) GPT-5.5 medium re-run (80 calls, ≈ 1.6 EUR), (2) Sonar hidden-reasoning
  probe (notebook 6b, 2 calls at 8,000 tokens, ≤ 0.3 EUR) and, if confirmed, Sonar re-run (80 calls, ≈ 2 EUR at
  1,500 tokens; would use most of the 3 EUR reserve → `BUDGET_EUR` must be raised for that).
* Place/entity extraction (slide set 8) follows the course schedule and starts when there is new credit
  (expected: new key from the lecturers or December credit).

### 4 Nov – GPT-5.5 medium re-run checked (1,000 tokens)
* 80/80 answers, none starved (min 370 words, median 690, max 763; old 500-token run: min 26, median 313).
* All 80 hit the 1,000-token limit → cut at the end (to be handled by the end truncation). Reasoning used less than
  the assumed ~500 tokens, so medium answers are ~1.8× longer than GPT low / temperature runs (median ~365–390 words)
  → length comparability limitation, same as for high/xhigh.
* Sonar probe (6b, 2 calls, 8,000 tokens): complete answers, 1,109–1,274 completion tokens, 5,266–6,100 chars.
  Reported tokens ≈ visible text → no hidden reasoning visible in the count. Old Sonar run (500 tokens) median 270 words,
  i.e. cut earlier than other 500-token settings. Re-run (≈1,700 tokens, ≈2 EUR) still open, decision pending.

### 4 Nov – Sonar re-run set up (1,700 tokens)
* Decision: re-run Sonar. Old answers were cut mid-sentence (76/80) at ~30 % of a full answer (median 1,741 chars vs.
  5,266–6,100 in the probe) → would understate the places Sonar mentions. Claude's short answers are complete, Sonar's were not.
* Limit **1,700 tokens** (`TOKEN_OVERRIDES`, probe max 1,274 + ~30 %). Estimated cost 1.7–2.2 EUR.
* `BUDGET_EUR` raised 17 → 19 (November spend before the run ≈ 16.2 EUR) → ~1 EUR reserve left this month.
* 80 old rows (27 Oct, 500 tokens) moved to `beijing_llm_descriptions_sonar_500tokens_ARCHIVE.csv`; main CSV 1,360 rows.
  `MODEL_FILTER = ["sonar-reasoning-pro"]` → only the 80 Sonar calls are open (checked without API calls).

### 4 Nov – Sonar re-run checked (1,700 tokens)
* 80/80 answers, all complete (none hit the limit, no <think> blocks, no errors). 704–1,412 completion tokens
  (median 1,063); 3,318–6,897 chars (median 5,250); 519–1,097 words (median 832).
* Citation markers [n] in 76 answers → removed by preprocessing as before.
* Estimated November spend now ≈ 17.7 EUR of BUDGET_EUR 19 (re-run ≈ 1.5 EUR). Main CSV complete: 1,440 rows.

### 4 Nov – Preprocessing + Excel export re-run
* `preprocessed/llm_descriptions_clean.csv` and `beijing_llm_generated_descriptions.xlsx` updated: 1,440 rows,
  incl. new GPT-5.5 medium (1,000) and Sonar (1,700). Sonar citation markers removed (0 left).
* Correction: Claude low/medium/high (500 tokens) also hit the limit in 80/80 answers (only 1–2 end complete), i.e. they
  are cut like Mistral and the 500-token GPT settings, not complete. All 500-token settings are cut at the end.
* Still hitting the higher limits: GPT-5.5 xhigh 10/80 at 3,000; GPT-5.5 high 1/80; Gemini high 1/80 → end truncation.

### 4 Nov – Spatial signature (slide set 8): extraction notebook set up
* New notebook `beijing_spatial_signature.ipynb` (sections 1–7 = extraction; normalisation, geocoding, spatial filter,
  KDE follow once the extraction has run). Outputs in `spatial_signature/`.
* **Scope:** only the 560 LLM descriptions needed for the mandatory analyses: A) GPT-5.5 temperature 0/0.5/1/1.5 (320),
  B) GPT-5.5, Claude Opus 4.8, Gemini 3.5 Flash at medium reasoning (240). Human texts follow once their collection is complete.
* **Method:** LLM extraction with GPT-5.5 (`reasoningEffort: "none"`, `temperature: 0`, maxTokens 2,000) on the cleaned
  texts. One call per text returns both lists (places + named entities) → half the cost of two passes. Slides: LLM is one of
  the four extraction options, GPT-5.5 is the suggested model for named entities. Boundary rule: anything that can be put on
  a map (incl. campus, restaurant, shop) = place; people, organisations, brands, events, foods, traditions = named entity.
  Names are copied as written (no translation).
* **Counting:** LLM lists distinct names only; mentions are counted in Python on the text (all occurrences, longest name
  first without overlaps, exact case first). `count_all` vs. `count_complete` (without the cut-off tail of answers that hit
  the token limit) → truncation decision can be made later without new calls. Names not found in the text are flagged.
* **Cost:** estimated ≈ 5 EUR for all 560. Current key: ≈ 1.8 EUR left (guard `BUDGET_EUR = 19.5` since 1 Nov) → ≈ 300 calls
  now, the rest with the new key (set `SPEND_SINCE` / `BUDGET_EUR` in section 2). Order is repetition by repetition across all
  7 settings, so a partial run stays balanced.
* Tested offline with a fake API answer (parsing, counting, budget stop) – no API calls.

## Open tasks (state 2 Nov)
- [ ] Reddit: copy threads by hand → `Beijing descriptions/forums/reddit_*.txt` (perspectives still thin: child, Christian, Muslim, Hindu).
- [ ] Douban: collect first-person posts slowly via browser (讨论 search: 北漂 感受/经历, 在北京生活 体验).
- [ ] Trip.com: manual attempt still open (or drop).
- [x] Chinese texts: no translation (lecturers, 3 Nov). Place names are extracted by an LLM in the original language.
- [x] GPT-5.5 medium: 500-token answers archived, limit 1,000 set (4 Nov).
- [x] GPT-5.5 medium: 80 calls run and checked (4 Nov).
- [x] Preprocessing and Excel export re-run (4 Nov).
- [x] Sonar re-run decided and set up (4 Nov).
- [x] Sonar: 80 calls run and checked (4 Nov).
- [ ] Sonar: token probe (notebook 6b, 2 calls) → if confirmed, raise the Sonar limit and re-run its 80 calls.
- [ ] Truncation: decide per output (flag mentions in the cut-off tail, see 4 Nov) instead of one global switch.
- [ ] Ask in class: answer length depends on the token limit → length-normalised comparison?
- [ ] Optional: U Tokyo Christian blog, copy by hand.
- [x] Extraction notebook for the 560 LLM descriptions set up (4 Nov).
- [ ] ON HOLD (4 Nov): ask lecturers whether places + named entities may be extracted in one combined call, or whether the
      suggested slide-12 prompt must be used in a separate call (≈ 10 instead of 5 EUR). Then run extraction (section 6).
- [ ] Slide set 8 (next session): place name extraction (multilingual GLiNER for Chinese texts?), normalisation,
      geocoding (Nominatim), spatial filter, KDE maps (A: GPT temperatures 64 maps, B: GPT/Claude/Gemini medium
      48 maps, plus human texts), named entity extraction with GPT-5.5 for Jaccard.

Done: 1,440 / 1,440 LLM answers (1 Nov), token probe and new limits (29 Oct), preprocessing incl. Tripadvisor
(2 Nov), presentation for 3 Nov.

