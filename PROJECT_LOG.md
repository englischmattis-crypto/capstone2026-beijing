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

### 4 Nov – Lecturers' email (Mariana & Mina) and follow-up
* Email points: (1) additional API keys can be requested (from the other lecturer than the first time); (2) no need to
  regenerate if satisfied; recommended limits: minimal/low/medium 500 → 1,000–1,500 if needed, high/xhigh 1,000–3,000 → 5,000,
  Gemini ≥ 1,500 → 3,000–5,000; (3) record maxTokens and used tokens per generation (already in the CSV: `max_tokens`,
  `prompt_tokens`, `completion_tokens`, `usage_raw`); (4) **human texts are to be translated into English before place and
  named entity extraction** (replaces the 3 Nov guidance), LLM or DeepL; (5) keep original data, processed data in separate files.
* **Claude Opus 4.8 medium re-run at 1,500 tokens** (upper value allowed for medium): at 500 all 80 answers were cut
  (≈ 1,400 chars vs. ≈ 3,600–4,000 for GPT/Gemini medium) → would bias model comparison B. Old rows →
  `beijing_llm_descriptions_claude_medium_500tokens_ARCHIVE.csv`. Claude low/high stay at 500 (not in analyses A/B, very
  close to medium; high optional if credit is left).
* **Spending limit removed** (`BUDGET_EUR = inf` in both notebooks): the current credit is used up before a new key is
  requested. Runs still stop after 5 failed calls in a row.
* Extraction notebook: section 5b **prompt test** (9 texts: combined call vs. places-only + slide-12 named-entity prompt)
  to decide on evidence. Reasons considered for separate calls: modular workflow (slides offer spaCy/GLiNER for places, which
  give no named entities), possibly better recall with one task per call, shorter outputs, same NE prompt across groups.
  For combined: half the cost, each name in exactly one list.
* Extraction now only uses cleaned texts that match the current raw answers (run_id + maxTokens) → old Claude medium texts
  are skipped until preprocessing is re-run.

### 4 Nov – Prompt test result → combined extraction call
* `spatial_signature/prompt_test.csv`: 7 texts (2,260–4,722 chars; 2 of the planned 9 missing, run stopped early).
* **Places:** combined vs. places-only almost identical (9–28 per text, differences of ±1, mostly spelling variants such
  as "Chaoyang district" / "Chaoyang").
* **Named entities:** the separate slide-12 prompt put places into the entity list in 6 of 7 texts despite "exclude
  geographic place entities" (e.g. Forbidden City, Summer Palace, Niujie Mosque, Line 10; up to 9 per text). The combined
  call kept the two lists clean (0 overlaps) and also caught foods, languages and customs (Peking roast duck, erhua, halal) –
  partly due to the examples in our prompt.
* Tokens: separate calls ≈ 1.7× the combined call.
* **Decision: combined call** (cleaner separation, same places, cheaper). Named-entity definition follows slide 12
  (people, institutions, culture, traditions, everyday life).

### 4 Nov – Claude high re-run added (2,500 tokens)
* Reason: keep token limits monotonic with reasoning effort. With medium at 1,500, high at 500 would be the only case
  where a higher effort gets a lower limit (GPT: 500 / 1,000 / 3,000 / 3,000; Gemini: 1,500 / 4,000 / 4,000 / 4,000).
  2,500 = same as xhigh; email allows 1,000–3,000 for high. maxTokens is a ceiling, unused tokens cost nothing.
* Claude limits now: low 500, medium 1,500, high 2,500, xhigh 2,500. Low stays at 500 (below the step, not in analyses A/B).
* 80 old high rows → `beijing_llm_descriptions_claude_high_500tokens_ARCHIVE.csv`; main CSV 1,283 rows (3 new medium answers already in), 157 Claude calls open.

### 4 Nov – Current key used up
* Claude medium re-run: 16/80 done (rep 1), then HTTP 403 "Cost limit reached" (internalErrorCode 201) → November credit empty.
* New answers: 637–1500 completion tokens (median 1286), 3737 chars median, 3 hit the 1,500 limit, 13/16 end complete.
* Spending estimate at the stop: ≈ 18.8 EUR for a 20 EUR credit → real cost ≈ 6–7 % above the estimate. Plan with estimate × 1.07.
* Open with the new key: 64 Claude medium + 80 Claude high, then preprocessing, export, extraction.

### 4 Nov – Translation of the Chinese human texts set up (DeepL)
* Preprocessing notebook, new section 2b: DeepL API Free (ZH → EN-US) for the 14 Chinese texts (12 Zhihu, Chinese Wikipedia,
  Baidu Baike; 74,161 characters). One tool for all texts → consistent translation; no u:ai credit needed.
* Originals unchanged; new file `preprocessed/human_texts_en.csv` with `text_clean` (original) and `text_en` (English;
  English documents copied unchanged). Long texts split at sentence/paragraph ends into chunks ≤ 4,000 characters.
* Cache by `doc_id` + hash of the original text → re-runs only translate new or changed documents.
* Key via environment variable `DEEPL_AUTH_KEY` or hidden input, never in the notebook. `deepl` added to requirements.txt.
* Tested offline with a fake translator (chunks, cache, output).

### 4 Nov – DeepL translation done and checked
* 14/14 Chinese texts translated (`preprocessed/human_texts_en.csv`), ≈ 74k of 500k DeepL Free characters.
* Checks: English ≈ 3.9–4.8 characters per Chinese character (normal); paragraph count identical before/after for the two
  chunked texts (308 / 337) → nothing lost at chunk borders; place names romanised in pinyin (Mentougou, Xizhimen, Shijia
  Hutong, Beijing Station). Only Chinese left: deliberate character explanations (“凸”, “内”/“外”) and one word (“完整”) in Baidu Baike.
* Note for extraction: the two encyclopedia texts are now ≈ 120k / 131k characters → must be extracted in chunks
  (output limit), the Zhihu posts in one call each.

### 4 Nov – Pipeline after extraction built (spatial notebook sections 8–11, no API credit)
* **8 Normalisation:** basic cleaning (quotes, spaces, leading "the", trailing abbreviation in brackets, case-insensitive
  matching); editable alias table `place_aliases.csv` (seeded with ~45 safe Beijing pairs, e.g. Yiheyuan → Summer Palace,
  Palace Museum → Forbidden City); `alias_suggestions.csv` lists further candidates (same name except a generic word) for
  manual review, nothing merged automatically. Excluded: city and country (slide 7). Subway lines and ring roads = no
  representative point → excluded from the KDE, counted separately.
* **9 Geocoding:** Nominatim (geopy), query "<place>, Beijing, China" per unique place, 1.1 s pause, cache
  `geocode_cache.csv`; manual overrides `geocode_manual.csv` (slide 8: e.g. Great Wall → a section inside Beijing).
* **10 Spatial filter:** Beijing municipality boundary from OSM via Nominatim (`beijing_boundary.geojson`); places outside,
  not found, or resolved only to the whole city → `geocode_review.csv` (sorted by mentions).
* **11 KDE:** weight = mentions summed over the 5 repetitions per model × setting × perspective (`COUNT_COL` = count_all or
  count_complete); weighted Gaussian kernel in UTM 50N, **same bandwidth (2 km) for all maps**, density normalised per map,
  one colour scale per analysis (90th percentile of map peaks); window ≈ 6th Ring Road, share outside reported.
  Output: 64 maps (A) + 48 maps (B) as PNG + one overview per analysis; `kde_summary.csv` (places, mentions, top places).
* Tested in the Claude workspace with synthetic place lists, a fake geocoder and an approximate outline (Nominatim not
  reachable there). Real test on the laptop once places are extracted.
* Open design choices to discuss: bandwidth (2 km), map window, count_all vs. count_complete.

### 6 Nov – Perspective coding of the human texts (audit of `perspective_hint`)
* Problem: some `perspective_hint` labels were guesses (e.g. "child" for Tripadvisor threads written by parents; "muslim" /
  "christian" for visitors who only *ask* for a mosque / Catholic church) or not one of the 16 perspectives (vegetarian,
  disability, solo female). Same issue as nearly using Indian authors as "Hindu".
* New file `Beijing descriptions/perspective_coding.csv` (all 80 documents): `perspective` = one of the 16 (or
  "none (general description)" / "other: …"), **`evidence`** = stated | implied | second-hand | third-person | general,
  `note` with the reason. Rule: a perspective counts as *stated* only if the author says it about themselves.
* Result (stated / implied / second-hand / third-person): international student 13/0/0/0, member of a family 2/2/0/34,
  first-time tourist 3/3/0/0, long-term local resident 2/0/0/0, single person, recent immigrant (internal migrant),
  high-income 1 each; domestic student, low-income, middle-income, Christian, Muslim only implied; older adult only
  second-hand/implied; **child, young adult, Hindu: none.**
* Decision: Indian authors are not coded as Hindu (nationality ≠ religion). New sources are coded the same way.

### 6 Nov – New sources for thin perspectives (human data notebook section 5e)
* 8 sources, downloaded by script (trafilatura), coded in `perspective_coding.csv`:
  child (stated, children's own answers on school/magazine pages – best available proxy, edited by adults):
  Nord Anglia BSB Sanlitun 2022, Beijing Kids "Picture Your Hometown" 2011, Beijing Kids "Beijing Eyes" 2019 (ages 5–6);
  Muslim: Bernama "Salam dari Beijing" 2024 (stated, Malay → DeepL), Halal Xplorer 2021 (implied);
  Christian: Liberian Christian student, EthicsDaily U:21 (stated), Expat Arrivals interview with Kara 2011 (implied);
  Hindu: RADII "Half-Diwali" 2017 (implied – Diwali practice, religion not stated).
* Not used: two texts by Indian authors without religion (Beijing Kids "Indian Food Heaven", China Daily vegetarian
  column) – nationality is not a proxy for religion and they fit no other perspective clearly.
* Reddit: blocked for the automated browser → only by hand.
* Preprocessing reads `blogs/perspective_blogs.csv`; translation section 2b now covers all non-English texts (Malay auto-detected).
* Accepted limitation: children and older adults rarely write online → second-hand / third-person accounts and
  adult-edited children's answers are used as proxies and labelled as such. Hindu stays implied only.

### 6 Nov – Reddit collected (manual saving, 11 threads)
* Reddit blocks automated access (robots.txt `Disallow: /` since July 2024, search `.json` blocked) → threads opened and saved
  by hand (`.json` or HTML) after a Google preview search (12 queries, ~90 results screened). No scraping, no workaround.
* 25 saved threads screened: **11 usable** → `forums/reddit_raw/reddit_01…11_<topic>_<subreddit>_<year>` (raw), parsed into
  `forums/reddit_posts.csv` + `beijing_reddit.txt` (one document per thread, ~98k characters). 14 unusable/duplicates →
  `_to_delete/reddit_unusable/` (pure advice threads, deleted posts, no Beijing places, politics).
* Cleaning: usernames and URLs removed, quoted text and markdown removed, comments < 12 words dropped; AMA thread (02): only
  post + OP answers (other comments mostly politics).
* New stated perspectives: **young adult** (02: 24-year-old local; 03: 25-year-old woman in Chaoyang), **Muslim** (09, visitor),
  long-term resident (04, 11), family of four (06); second-hand low-income/older adult (08, social housing).
  Coding in `perspective_coding.csv`. Still missing as stated: Hindu, Christian, child, older adult (first-hand).
* Finding for the limitations: Reddit is dominated by expat/travel advice; first-person resident accounts are rare.

### 6 Nov – Third (final) search for missing perspectives → closed
* Targeted web searches for Hindu, Christian, child and older adult (first-hand) in Beijing. Checked and not usable:
  Beijing Kids interview with a 10-year-old (2011: ~40 words, no places); Christian Today "Churches I have been to"
  (Christian stated, Beijing residence only implied, ~145 words, 1 place); China Daily column by a retiree (page removed).
  Hindu: no first-person Beijing account found at all (only news on embassy Diwali events and Wikipedia).
* **Decision: search closed.** Final coverage is documented in `perspective_coding.csv`. Limitations for the report: no
  stated Hindu perspective (implied only, RADII); children only via adult-edited answers; older adults only
  second-hand/implied; Christian and Muslim each 1–2 stated sources. Likely reasons: small Hindu community in Beijing,
  children/older adults rarely write online, English-language platforms dominated by expats and tourists.

### 6 Nov – Reddit batch 2 (5 more threads)
* 8 more saved threads screened: 5 usable → `reddit_12…16` (Christian teen catechumen in Beijing, 22-year-old Christian
  woman in Beijing, "How's living in Beijing like?", UK Muslim couple's Beijing trip diary, PKU student life questions);
  3 dropped (nightlife question, moving question, student loneliness – hardly any places).
* Threads 12 and 13: only post + OP replies (other comments general theology). Thread 12 is written by a 17-year-old
  (minor): no username stored, text used only for place extraction.
* Reddit total: 16 threads, ~158k characters. Christian now stated in 3 sources (incl. EthicsDaily), Muslim stated in 3.
 (state 2 Nov)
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
- [x] Prompt test done → combined call (4 Nov).
- [ ] Claude medium (1,500) + high (2,500) re-run (iteration notebook section 7, 160 calls) → preprocessing → Excel export.
- [ ] Use up the current credit, then request a new u:ai key (from the other lecturer).
- [x] Normalisation, geocoding, spatial filter, KDE built (sections 8–11, 4 Nov).
- [ ] Extraction of the 560 descriptions (section 6), then run sections 7–11 and review aliases / geocoding by hand.
- [x] Translation section set up (4 Nov).
- [x] DeepL translation run and checked (4 Nov).
- [ ] Extract places + named entities from the English human texts (after the human collection is complete).
- [ ] Slide set 8 (next session): place name extraction (multilingual GLiNER for Chinese texts?), normalisation,
      geocoding (Nominatim), spatial filter, KDE maps (A: GPT temperatures 64 maps, B: GPT/Claude/Gemini medium
      48 maps, plus human texts), named entity extraction with GPT-5.5 for Jaccard.

Done: 1,440 / 1,440 LLM answers (1 Nov), token probe and new limits (29 Oct), preprocessing incl. Tripadvisor
(2 Nov), presentation for 3 Nov.


## 8 Nov 2026 – Section 5e fix (perspective blogs)
- 5e crashed with `NameError: BLOG_DIR` (only defined in 5d) → 5e now defines `BLOG_DIR` and `MANUAL_DIR` itself.
- New: if `Beijing descriptions/blogs/manual/pb_XX.txt` exists it is used instead of the download (method "manual copy via browser", logged in sources_log).
- pb_06 (gfmarchives, 403 for the script) copied manually via browser → `manual/pb_06.txt` (~800 words, article body without editor's note/bio).
- pb_02, pb_03 (beijing-kids.com): article pages do not respond at all (browser + curl 170 s, 0 bytes; homepage loads slowly); pb_02 not in the Wayback Machine. Kept as "failed" → excluded in preprocessing. Retry later; if the site comes back, save the text as `manual/pb_02.txt` / `pb_03.txt`.
- Consequence: child perspective (stated) = pb_01 only + earlier beijingkids family profiles; documented as limitation.

## 9 Nov 2026 – More child-perspective sources, preprocessing check
- 5e rerun: pb_02 now downloaded by script (beijing-kids.com responded again); pb_03 still times out → user checks manually.
- Added pb_09–pb_12 (parent-written "Beijing with kids" posts; child perspective coded "second-hand"; three are tourist trips, pb_12 apparently Beijing-based). beijingtourism.org family itinerary not reachable and likely commercial → dropped.
- Preprocessing check: 114 human docs; 26 non-English docs translated with DeepL (25 zh, 1 ms), no gaps. LLM clean file 1,296 rows.
- Note: GPT-5.5 medium (max 1000 tokens) hits the limit in 80/80 texts (only 2 end complete), while Claude medium (1500) and Gemini medium (4000) mostly finish → analysis B compares truncated GPT texts with complete ones. To discuss / possibly raise GPT medium once credit is available.
- Rerun 9 Nov: pb_02 timed out again and its text was lost (5e re-downloaded everything). Fix: successful downloads are now cached in `blogs/cache/pb_XX.txt` and reused (order: manual > cache > download). pb_12 (520 for the script) copied via browser → `manual/pb_12.txt`; author bio names a Beijing tour-agency owner (noted in coding). pb_02, pb_03 still open (beijing-kids.com hangs).
- pb_02 recovered from a Windows "Previous versions" copy of perspective_blogs.csv (9 Nov, ~18:00) → `manual/pb_02.txt` (2,671 chars, text unchanged). Only pb_03 remains missing.

## 11 Nov 2026 – New instructions from the lecturers
- **Translation now with GPT-5.5** (lecturers). Preprocessing 2b rewritten: gpt-5.5, reasoning none, temperature 0, maxTokens 6,000, chunks ≤ 2,500 characters, prompt = faithful complete translation, place names in common English form or pinyin. Every call logged in `preprocessed/translation_calls.csv` (maxTokens + tokens used); counted in the spending guard of the spatial notebook. DeepL output kept as `preprocessed/human_texts_en_deepl_ARCHIVE.csv` (not used). Tested offline with a mock API. Needs API credit (estimate ≈ 3 EUR for 26 texts).
- Extra API key possible: first key came from Mina → request the new one from Mariana.
- Token guidance (500 → 1,000/1,500 for minimal/low/medium; 1,000/3,000 → 5,000 for high/xhigh; Gemini ≥ 1,500): our limits are within it. GPT-5.5 medium (1,000) is cut in 80/80 texts → rerun at 1,500 once credit is available (document as change of settings).
- Check for model reasoning in the descriptions: none of the 1,296 cleaned texts contains reasoning/meta text (no `<think>`, no "the user", "Let me …" etc.).
- README: lecturers announced a required README structure, but no template found in the course material yet → adapt README when it is published. (Updated to the current state on 30 Nov.)

## 12 Nov 2026 – Offline fallback prepared (not yet used)
- API still blocked (403, internalErrorCode 201 "Cost limit reached"); IT contacted. Lecturers allow spaCy / GLiNER / Irchel Geoparser if no credit. Decision: wait ~24 h for the API, otherwise fall back.
- Prepared: spatial notebook switch `EXTRACTION_METHOD` ("gpt" | "gliner", currently "gliner" → set to "gpt" if the API works). Section 6b = GLiNER (urchade/gliner_medium-v2.1, threshold 0.5, 12 place + 10 entity labels, filter for generic words), 7b = human-text long tables. Outputs per method in `spatial_signature/<method>/`. Districts now flagged "district (large area, no point)" instead of "whole city". Preprocessing 2b: DeepL archive as fallback if GPT-5.5 translation fails.
- Tested once end to end on 14 descriptions + 3 human texts (extraction → geocoding → KDE maps ok); latest filter/district tweaks not re-tested.

## 12 Nov 2026 (evening) – Switch to the offline method, results for the progress presentation
- Decision: API raise only works in the u:ai chat, not the API → no further u:ai runs. Claude medium stays at 16 of 80 (rep 1, all 16 perspectives), GPT-5.5 medium not re-run. Human texts: DeepL translation (GPT-5.5 not available).
- GLiNER run (`EXTRACTION_METHOD = "gliner"`): 496 LLM descriptions + 118 human texts → `spatial_signature/gliner/`. 6,647 place mentions (557 raw names → 524 after aliases), 2,195 entity mentions (559 distinct); human texts 2,590 place / 1,894 entity mentions.
- Filters added after review: generic plurals ("Korean restaurants"), pronouns and family words ("He", "Mom"), possessives. 
- Geocoding review: Gulou → Miyun (wrong), Peking University → new Changping campus (wrong), countries → their embassies ("India" → Embassy of India). Fixes: rule "foreign place (matched an embassy)" (11 places excluded), 40 entries in `geocode_manual.csv` (26 approximate manual points from known locations, marked "check on map", 2 corrections, 12 exclusions). Districts flagged "district (large area, no point)".
- KDE: 302 places, 6,247 of 7,461 mentions (84%). Basemap switched to Esri World Gray Canvas (CartoDB now needs an API key).
- First results: KDE similarity (cosine) between temperatures 0.94–0.97, between models 0.79–0.93, between perspectives 0.58 (A) / 0.74 (B). Claude more dispersed (mean distance to Forbidden City 7.6 km vs 5.3–5.5). Entities: LLM 4.4 per text, 76 % food; human 16.1 per text, more people/organisations.
- Progress presentation (Slides artifact, 9 slides) for 17 Nov.

## 14 Nov 2026 – Checks, truncation decision, presentation PDF
- Usability checks (lecturers: check that outputs are meaningful): descriptions ok (no refusals/meta text, no foreign language, no loops, ≥ 343 words; at t=0 10 of 80 are exact duplicates of another repetition). Places: 39/40 random places correct. Named entities: only ~21/40 are real names, many generic food words → filter/lowercase before Jaccard.
- Plausibility vs. Vienna paper (COSIT 2026 draft): same patterns (tourists most central, locals broader, Muslim perspective at an off-centre community hub, students at university clusters, foreign places excluded, places more stable than entities across runs). Our Jaccard values lower (5 vs 20 runs, set-based vs frequency-weighted, GLiNER noise). Metrics in `spatial_signature/gliner/perspective_metrics.csv`.
- Truncation: not required by recaps (announced in own last presentation). Checked: 386 of 496 texts have an incomplete tail (almost only GPT-5.5), tails hold 242 of 6,247 KDE mentions (3.9 %), mostly valid places; KDE surfaces with/without tails 0.998 similar. Decision: no truncation, only names cut off at the very end and found nowhere else are dropped (5: Sih, bir, Hujial, northern noodles, Xinjiang skewers) → `names_cut_off.csv`.
- Translation: DeepL was used before GPT-5.5 was required; without API credit it is kept.
- Corrected number: 10,892 place mentions in the LLM texts (6,645 = rows), 8,303 in the human texts.
- Presentation restyled to the layout of the last deck → `presentations/Beijing_Spatial_Signature_Progress.pdf` (9 slides).

## 25 Nov 2026 – Semantic signature (Jaccard)
- Remaining 144 Claude runs (medium 64, high 80) generated with the shared course key → 1,440 descriptions complete. Claude medium: 12 of 80 hit the 1,500-token limit; high: 0 of 80. No reasoning text.
- Recap 24 Nov: KDE must be weighted by mention frequency → ours is (count_all summed over repetitions), no change.
- New notebook `beijing_semantic_signature.ipynb` + `ner_tools.py` (shared extraction/cleaning helpers, same settings as the spatial notebook):
  - Extracts the 880 descriptions outside A/B with the same method (GLiNER, or GPT-5.5 via u:ai with `RUN_GPT = True`), appending to the shared `spatial_signature/<method>/extraction_raw.csv`.
  - Names for Jaccard: places with the same aliases, Beijing/China removed; entities lower-case without accents, kept = proper names + culture-specific terms in `semantic_signature/entity_whitelist.csv` (jianbing, baozi, iftar, ...), generic English food words dropped.
  - Jaccard (set, optional weighted/Ruzicka): stability across repetitions, cross-perspective (16×16, mean of 18 configurations), cross-configuration (18×18, mean of 16 perspectives). Heatmaps + CSVs in `semantic_signature/<method>/`.
- Test on 536 descriptions: places more stable than entities (0.21 vs 0.15, as in the Vienna paper); most similar perspectives: domestic / international student, single person / young adult; least similar: tourist / Muslim (0.07).
- Embeddings (cosine, text-embedding-3-large) follow once the Moodle notebook is available.
- 25 Nov (later): aligned with the lecturers' base code (JaccardIndex_baseCode, TextEmbedding_text3_Heatmap_baseCode). Comparisons now use the mean over all individual description pairs (25 between two groups, 10 within a group = diagonal/stability) instead of pooled sets; set-based Jaccard only (as in the base code). Export also in the lecturers' format (`jaccard_places.csv`, `jaccard_entities.csv`: model, configuration, perspective, name, iteration_1-5). Heatmaps for one configuration/perspective (as in their examples) or the mean.
- Embeddings (sections 10–11): text-embedding-3-large exactly as in the lecturers' notebook (tiktoken cl100k_base, chunks ≤ 8,000 tokens, weighted mean, normalised, cache per text in `semantic_signature/text3_embedding_cache/`). Class key only via env variable `OPENAI_API_KEY` or hidden input, `RUN_EMBEDDINGS` safety switch. 1,440 cleaned descriptions = 1.07M tokens ≈ 0.14 USD, no text needs chunking. Cosine uses the same aggregation as Jaccard. Tested with a fake client (no API call).
- 26 Nov: kernel crashes/hangs in the semantic notebook were caused by PyTorch (GLiNER) and numpy/matplotlib in the same Windows kernel (OpenMP conflict). Fix: GLiNER now runs in a separate process (`gliner_worker.py`), PyTorch never enters the notebook kernel; "Mean of empty slice" warnings suppressed (groups without names are NaN by design); section 11 skips with a message until embeddings exist. Full run tested with all 1,440 extractions: ≈ 20 s, no errors.

## 26 Nov 2026 – Semantic signature results and presentation (1 Dec)
- Embeddings: 1,440 descriptions with text-embedding-3-large (class key), 1,430 cache files (10 identical texts at t=0).
- Mean similarity (within perspective / between configurations / between perspectives): places 0.27 / 0.15 / 0.13, entities 0.21 / 0.14 / 0.09, cosine 0.94 / 0.89 / 0.78 → perspective changes content more than model or settings.
- Perspectives: most similar domestic / international student (cosine 0.92, places 0.30); least similar Hindu / child (0.64). Separation index (Vienna paper) highest for Hindu 0.33, Muslim 0.31, Christian 0.28, child 0.26. Muslim / Hindu share almost no entities; Muslim / high income share only landmarks (places 0.06).
- Configurations: same model 0.92 vs different 0.88 (places 0.22 vs 0.13); GPT temperatures 0.94; most different Mistral, Gemini, Claude low. Measures agree on configurations (Spearman 0.73–0.86), less on perspectives (0.51–0.63).
- GPT stability: places 0.51 → 0.23 and entities 0.35 → 0.13 from t=0 to t=1.5; entities 0.16 → 0.37 from reasoning low to high.
- Presentation (7 slides, same layout as the last deck) → `presentations/Beijing_Semantic_Signature_Progress.pdf`.

## 30 Nov 2026 – README and GitHub update
- README updated to the current state (spatial + semantic signature, DeepL translation, GLiNER, run order, credentials). `requirements.txt` + numpy, tiktoken, openai. `.gitignore` + `_to_delete/`, temp scripts, embedding cache (re-creatable), lecturers' base-code notebooks, `*.env`.
- pb_03 (Beijing Kids "Beijing Eyes", 2019, child perspective) dropped: beijing-kids.com never loads (timeout). Removed from the source list (section 5e), `perspective_blogs.csv` and `perspective_coding.csv`. Kept in `sources_log.csv` as "no access" (lecturers: document sources without data). It had no text, so no analysis result changes.

## 4 Dec 2026 – AI–human alignment (recap 1 Dec)
- Task: same methods as AI–AI (Jaccard places/entities, cosine of text-embedding-3-large) for LLM vs. human texts; presentation 15 Dec (cross-configuration required, cross-perspective optional).
- New notebook `beijing_ai_human_alignment.ipynb` (reads outputs of the spatial and semantic notebooks). Human names cleaned with the same rules as the LLM names (aliases, Beijing/China removed, entity whitelist + proper names). Human perspective from `perspective_coding.csv` mapped to the 16 LLM perspectives (general/other → "general / mixed"); source groups: encyclopedias & guides (8), forums English (29), forums Chinese (23), blogs & magazines (58).
- Aggregation as before: mean over all description–text pairs. Cross-configuration: 18 configurations × (all human, 4 source groups, same perspective). Cross-perspective: 16 LLM × 17 human perspectives, matching gain = matched − all human. Human–human between groups and perspectives.
- Embeddings of the 118 human texts: same code/cache as the semantic notebook, 271k tokens ≈ 0.04 USD (class key), run by Mattis with `RUN_EMBEDDINGS = True`.
- First Jaccard results (offline test): AI–human places 0.019 / entities 0.006 (all pairs), 0.030 / 0.013 with matched perspective; human–human 0.010 / 0.006. Very low because the human texts differ strongly in length and kind (median 7 places per forum post, ~200 per encyclopedia vs. 12 per LLM text). Closest to the human texts: GPT-5.5 high/xhigh, Claude medium/xhigh, Sonar (places); furthest: Claude low, Gemini, Mistral.
- Human KDE added (Mattis, 4 Dec: "why not, it's local"): spatial notebook section 12 = same cleaning, geocoding (same cache + manual file), checks and KDE as sections 8–11 for the 118 human texts. Maps per source group (+ all human) and per human perspective → `spatial_signature/gliner/human/`. 1,240 new names to geocode (≈ 25 min Nominatim, once). Code tested with a dummy geocoder (no network); real points need the review in `geocode_review_human.csv`.
- Map layout (Mattis' review, 4 Dec): the old window (fixed box ≈ 6th Ring Road) cut points at the map edge and did not show the search area. Now: search area = municipality boundary (density 0 outside), main map = ±25 km around the Forbidden City + 4 km margin, only points inside ±25 km are drawn and enter the displayed density (no half-cut blobs at the edge; normalised by the total weight of all points). Locator inset on every map: boundary, frame of the main map, all points (red = outside the main map). Whole municipality as main map was tested and rejected: the city shrinks to one blob. Applies to LLM maps (A, B) and human maps → re-run sections 11–12.
- Human perspectives on the maps: "other: …" codes and the general texts merged into "general / other" (as in the alignment notebook, label renamed there too). Titles show texts with mapped places / all texts; perspectives without any place inside Beijing get no map (Hindu 1 text, middle-income 1 text: their texts name no geocodable place in Beijing).

## 5 Dec 2026 – AI–human results and presentation (15 Dec)
- Alignment notebook run by Mattis (human embeddings 118 texts, class key). Human KDE maps re-run with the new layout.
- Results: AI–human (all pairs) places 0.019 / entities 0.006 / cosine 0.50; same perspective 0.030 / 0.013 / 0.62; human–human 0.010 / 0.006 / 0.44 → matched perspectives closer in every measure, LLM texts closer to the human texts than those are to each other.
- Configurations: higher reasoning effort closer (GPT-5.5 low → high: entities 0.003 → 0.011, cosine 0.49 → 0.52), temperature no effect (0.494–0.497); furthest Claude low, Gemini, Mistral. Rank agreement of the measures 0.67–0.88.
- Perspectives: cosine matching gain positive for 15 of 16 (not older adult); Muslim resident strongest match among perspectives with > 3 human texts in all measures (Niujie Mosque, Xicheng, halal, Ramadan); older adult: human texts = Great Wall trips, LLM = parks and morning exercise. Perspectives with 1–3 human texts = examples only.
- Presentation (7 slides, same layout) → `presentations/Beijing_AI_Human_Alignment_Progress.pdf`.
- 5 Dec, KDE layout decisions: frame stays ±25 km around the Forbidden City (Beijing municipality ≈ 16,500 km² ≈ 40 × Vienna, 62 % mountains; whole-municipality frame tested → one blob). Shared colour scale kept (comparability); own scale per map (Vienna paper) rejected because it makes single mentions look like hotspots. Minimum data for a heat surface (human maps): ≥ 2 texts with places in Beijing (search area) and ≥ 5 places inside the frame, else points only (nothing excluded); titles show texts · mentions · places on the map. First version counted only texts inside the frame, which turned recent immigrant (2 texts, 20 places) into points only; corrected because the frame is a display choice, not part of the data. Points only: older adult, high income, single person, domestic student. Forbidden City cross removed from all maps. The rule only decides how a map is drawn; no analysis value changes. Exclave in the boundary = Qinghe Farm (Beijing-administered, in Tianjin's Ninghe district).
- Deck 15 Dec updated after the re-run: slide 6 map pair (GPT-5.5 medium B vs. 9 human texts, Muslim resident) replaced with the new maps without the Forbidden City cross; human title now shows texts · mentions · places. Rest of the deck unchanged.

## 18 Dec 2026 – Repository restructured for submission (slide set 11)

* New slide set 11 (written report + GitHub repository) gives a proposed repository structure. Everything was moved with `git mv` (history kept) into `data/llm`, `data/human`, `data/reference` and `results/spatial_signature`, `results/semantic_signature/{llm,human,llm_human,human_human}`. Notebooks renamed `01_…`–`06_…` in run order, all paths in the notebooks updated. The extraction-method subfolder (`gliner/`) was dropped because only GLiNER was used; the raw extraction files now carry the method in their name (`extraction_raw_gliner.csv`).
* New notebook `07_result_series.ipynb`: the figure series from slide sets 9/10 that so far existed only as aggregated matrices. These are 18 cross-perspective Jaccard bar charts, 18 cross-perspective cosine heatmaps (16×16), 16 cross-configuration cosine heatmaps (18×18), 2 human source Jaccard matrices, 32 LLM–human Jaccard heatmaps and 16 LLM–human cosine heatmaps (18 × 15 sources), and 1 human–human cosine heatmap, each with its CSV. It uses only the existing embeddings and name sets (no API). Check: the mean of the 18 cross-perspective cosine matrices equals the earlier aggregated matrix, and the bar-chart values equal `jaccard_stability.csv`.
* Human "source" = the 15 sources (Reddit, Zhihu, Beijing Kids …), value = mean over all texts of the source.
* `data/llm/token_usage_by_configuration.csv` added (for the report: 1,440 calls, 472,800 prompt + 1,757,324 completion tokens).
* README rewritten for classmates (what to use, structure, data tables with links, methods, reproduction).
