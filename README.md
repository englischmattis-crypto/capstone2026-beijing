# capstone-beijing

LLM-generated vs. human-written descriptions of **Beijing, China** from 16 perspectives
("Whose City Is It?"). LP Capstone Project, University of Vienna, WS 2026/27.

* **Author:** Mattis Englisch (englisch.mattis@gmail.com)
* **Lecturers:** Mina Karimi, Mariana Vallejo Velazquez
* **Status (3 Nov 2026):** data collection and preprocessing done, spatial analysis (KDE) next.
  Open tasks and the full history of decisions: [`PROJECT_LOG.md`](PROJECT_LOG.md).

## Files and folders

| Path | Content |
|---|---|
| `beijing_perspectives_iteration.ipynb` | LLM data collection via the u:ai API (5 models, 18 settings, 16 perspectives, 5 repetitions = 1,440 calls) + Moodle export |
| `beijing_llm_descriptions.csv` | **Raw** LLM answers, one row per call (settings, prompt, answer, token usage, timestamp) |
| `beijing_llm_generated_descriptions.xlsx` | Moodle template filled from the CSV (`city_llm_generated_descriptions.xlsx` = empty template) |
| `*_ARCHIVE.csv`, `token_probe.csv`, `beijing_llm_errors.csv` | Old runs with too-small token limits (not used), token test, log of failed calls. Kept to document decisions |
| `beijing_human_data_collection.ipynb` | Human data: websites, Chinese Wikipedia, Beijing Kids, study-abroad blogs (+ notes on forums) |
| `Beijing descriptions/` | **Raw** human texts: `websites/`, `blogs/`, `forums/` (CSV + combined TXT) and `sources_log.csv` |
| `beijing_preprocessing.ipynb` | Cleaning of LLM answers and human texts (raw files stay unchanged) |
| `preprocessed/` | **Processed** data: `llm_descriptions_clean.csv` (1,440 rows), `human_texts_clean.csv` (80 documents), summary tables |

**Main columns**
* `llm_descriptions_clean.csv`: `run_id`, `model`, `reasoning_effort`, `temperature`, `max_tokens`, `perspective_id`,
  `perspective`, `repetition`, `completion_tokens`, `hit_token_limit`, `ends_complete`, `had_formula`, `n_words`, `text_clean`
* `human_texts_clean.csv`: `doc_id`, `source`, `language` (en/zh), `type`, `perspective_hint`, `url`, `published`,
  `text_clean`, `n_words_en`, `n_chars_zh`
* `sources_log.csv`: `source`, `url`, `file`, `access_date`, `characters`, `method`, `status` (ok / no access / no data)

## Methods (short)

1. **LLM descriptions:** prompt and perspectives exactly as in the course notebook `perspectives_prompt.ipynb`,
   `city_name = "Beijing, China"`. Settings from slide set 5. `maxTokens` 500 (Gemini 1,500), raised after a
   token test for six reasoning settings (Gemini low/medium/high 4,000, GPT-5.5 high/xhigh 3,000, Claude xhigh 2,500).
   The limit is stored in every row.
2. **Human descriptions:** course sample scripts (MediaWiki API, requests, BeautifulSoup, trafilatura), WordPress
   REST API, or manual copy in the browser where scripts were blocked. Method and status of every source in
   `sources_log.csv`, including sources without access. No translation (lecturers' decision, 3 Nov): Chinese texts stay in Chinese, place names are extracted by an LLM in the original language.
3. **Preprocessing:** removal of citation markers, markdown, LaTeX, website leftovers, URLs, e-mails and phone
   numbers. Flags for token limit, incomplete last sentence and formulas. Truncation of incomplete sentences is
   prepared but switched off (last step).

**Run order:** `beijing_human_data_collection.ipynb` → `beijing_perspectives_iteration.ipynb` → `beijing_preprocessing.ipynb`

## Requirements

Python 3.11+, packages in `requirements.txt` (`pip install -r requirements.txt`).
The LLM notebook needs u:ai API credentials (`CLIENT_ID`, `CLIENT_SECRET`). They are entered at runtime with
`getpass` and are **never stored in the repository**.

## Licence and usage

Private repository for course work. The **human texts** come from third-party websites (Wikipedia: CC BY-SA,
others copyrighted, e.g. Britannica, Tripadvisor, Zhihu) and are used only for research under the EU text and data
mining exception (§42h UrhG): public pages only, no usernames stored, not for redistribution.
**LLM answers** are pure AI output and generally not protected by copyright.

## Related sources

* Course: LP Capstone Project WS 2026, University of Vienna (Moodle, slide sets 1–8)
* Reference papers: "Whose city is it? Mapping perceived urban livability with citizen-guided AI", and the COSIT 2026 paper on perspectives (Vienna)
