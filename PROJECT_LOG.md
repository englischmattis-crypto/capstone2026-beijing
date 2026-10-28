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
| `beijing_llm_descriptions_gemini_500tokens_ARCHIVE.csv` | First Gemini run at 500 tokens (320 calls). **Not used for the analysis** – kept to document why the token limit was raised. |
| `beijing_human_data_collection.ipynb` | Human data: Wikipedia, Wikivoyage, Wikitravel, Britannica, official city websites (+ notes on Zhihu). |
| `Beijing descriptions/websites/` | Human narrative texts (6 English sources + Chinese Wikipedia + Baidu Baike). |
| `Beijing descriptions/blogs/` | Beijing Kids family profiles + study-abroad blogs (CSV + combined TXT). |
| `Beijing descriptions/forums/` | Zhihu forum answers (12, Chinese), CSV + combined TXT. |
| `Beijing descriptions/sources_log.csv` | Every human source with URL, access date, size and collection method. |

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

* `maxTokens`: 500 for all models, **1,500 for Gemini 3.5 Flash** (see 28 Oct).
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

## Open tasks
- [ ] Run the remaining 640 calls (Gemini 1500 → GPT reasoning), re-export the Excel file, check GPT *xhigh* for
      cut-off answers.
- [ ] Preprocessing (EH05, 3/5 Nov): remove HTML leftovers, ids, Sonar `[n]` markers; decide how to handle the
      Chinese Zhihu texts (translation or multilingual embeddings).
- [ ] 5-minute presentation (slide set 6): name + city / human data / AI data / preprocessing / what remains.
- [ ] Run cells 5c + 5d in the human-data notebook (Chinese Wikipedia, Beijing Kids, student blogs); copy short/failed blog posts by hand.
- [ ] Reddit: copy threads by hand (see chat 28 Oct for the list) → `Beijing descriptions/forums/reddit_*.txt`.
- [ ] Ask in class: Reddit (approval needed), cut-off Claude *xhigh* answers.
