# capstone-beijing

LLM-generated vs. human-written descriptions of **Beijing, China** from 16 perspectives
("Whose City Is It?"). LP Capstone Project, University of Vienna, WS 2026/27.

* **Author:** Mattis Englisch (englisch.mattis@gmail.com)
* **Lecturers:** Mina Karimi, Mariana Vallejo Velazquez
* **Status (30 Nov 2026):** data collection, preprocessing, spatial signature (KDE) and semantic signature
  (Jaccard, text embeddings) done for all 1,440 LLM descriptions. Next: geocoding/KDE of the human texts and
  LLM vs. human comparison. Full history of decisions: [`PROJECT_LOG.md`](PROJECT_LOG.md).

## Files and folders

| Path | Content |
|---|---|
| `beijing_perspectives_iteration.ipynb` | LLM data collection via the u:ai API (5 models, 18 settings, 16 perspectives, 5 repetitions = 1,440 calls) + Moodle export |
| `beijing_llm_descriptions.csv` | **Raw** LLM answers, one row per call (settings, prompt, answer, token usage, timestamp) |
| `beijing_llm_generated_descriptions.xlsx` | Moodle template filled from the CSV (`city_llm_generated_descriptions.xlsx` = empty template) |
| `*_ARCHIVE.csv`, `token_probe.csv`, `beijing_llm_errors.csv` | Old runs with too-small token limits (not used), token test, log of failed calls. Kept to document decisions |
| `beijing_human_data_collection.ipynb` | Human data: websites, Chinese Wikipedia, Beijing Kids, perspective blogs, forums |
| `Beijing descriptions/` | **Raw** human texts: `websites/`, `blogs/`, `forums/` (CSV + combined TXT), `sources_log.csv`, `perspective_coding.csv` (evidence-based perspective per text) |
| `beijing_preprocessing.ipynb` | Cleaning of LLM answers and human texts, translation of the Chinese texts (raw files stay unchanged) |
| `preprocessed/` | **Processed** data: `llm_descriptions_clean.csv` (1,440), `human_texts_clean.csv` and `human_texts_en.csv` (118 texts), summary tables |
| `beijing_spatial_signature.ipynb` | Place and named-entity extraction, geocoding, weighted KDE (analysis A: GPT-5.5 temperatures, B: models at medium) |
| `ner_tools.py`, `gliner_worker.py` | Shared extraction/cleaning helpers; GLiNER runs in a separate process (avoids PyTorch/OpenMP kernel crashes on Windows) |
| `spatial_signature/` | Geocoding cache, manual corrections (`geocode_manual.csv`), aliases, Beijing boundary; results per method in `gliner/` (extractions, geocoded places, KDE maps, metrics) |
| `beijing_semantic_signature.ipynb` | Jaccard (places, entities) and cosine similarity of text-embedding-3-large embeddings: stability, cross-perspective, cross-configuration |
| `semantic_signature/` | Entity whitelist, embeddings (`text3_embeddings.npy` + metadata), results in `gliner/` (CSVs in the lecturers' format, heatmaps) |
| `beijing_ai_human_alignment.ipynb` | AI–human alignment: Jaccard (places, entities) and cosine between the LLM descriptions and the 118 human texts (cross-configuration, cross-perspective), plus human–human |
| `ai_human_alignment/` | Results of the alignment notebook (CSVs, heatmaps); human embeddings in `semantic_signature/text3_embeddings_human.npy` |
| `presentations/` | Progress presentations (17 Nov spatial signature, 1 Dec semantic signature) |

**Main columns**
* `llm_descriptions_clean.csv`: `run_id`, `model`, `reasoning_effort`, `temperature`, `max_tokens`, `perspective_id`,
  `perspective`, `repetition`, `completion_tokens`, `hit_token_limit`, `ends_complete`, `had_formula`, `n_words`, `text_clean`
* `human_texts_clean.csv`: `doc_id`, `source`, `language` (en/zh), `type`, `perspective_hint`, `url`, `published`,
  `text_clean`, `n_words_en`, `n_chars_zh`
* `sources_log.csv`: `source`, `url`, `file`, `access_date`, `characters`, `method`, `status` (ok / no access / no data)
* `jaccard_places.csv`, `jaccard_entities.csv`: `model`, `configuration`, `perspective`, `name`, `iteration_1` to `iteration_5`

## Methods (short)

1. **LLM descriptions:** prompt and perspectives exactly as in the course notebook `perspectives_prompt.ipynb`,
   `city_name = "Beijing, China"`. Settings from slide set 5, token limits raised after a token test (stored in every row).
2. **Human descriptions:** course sample scripts (MediaWiki API, requests, BeautifulSoup, trafilatura), WordPress
   REST API, or manual copy in the browser where scripts were blocked. Method and status of every source in
   `sources_log.csv`. No usernames stored.
3. **Preprocessing:** removal of citation markers, markdown, LaTeX, website leftovers, URLs, e-mails and phone numbers.
   Chinese texts translated with DeepL (done before GPT-5.5 translation was required, kept since the API was
   blocked). No truncation of incomplete endings; only names cut off at the very end and found nowhere else are dropped.
4. **Spatial signature:** places and named entities extracted with GLiNER (`urchade/gliner_medium-v2.1`, threshold 0.5,
   offline method allowed by the lecturers while the API was blocked), geocoded with Nominatim plus manual
   corrections, KDE weighted by mention frequency (EPSG:32650, bandwidth 2 km, 250 m cells).
5. **Semantic signature:** set-based Jaccard per description pair and cosine similarity of text-embedding-3-large
   embeddings, aggregated as in the lecturers' base code (mean over all description pairs).

**Run order:** `beijing_human_data_collection.ipynb` → `beijing_perspectives_iteration.ipynb` →
`beijing_preprocessing.ipynb` → `beijing_spatial_signature.ipynb` → `beijing_semantic_signature.ipynb` → `beijing_ai_human_alignment.ipynb`

## Requirements

Python 3.11+, packages in `requirements.txt` (`pip install -r requirements.txt`).
API credentials (u:ai `CLIENT_ID`/`CLIENT_SECRET`, DeepL, `OPENAI_API_KEY`) are read from environment variables
or entered at runtime with `getpass` and are **never stored in the repository**. Every API step has a switch
(`RUN_...`) and cached results, so the notebooks run without credentials.

## Licence and usage

Private repository for course work. The **human texts** come from third-party websites (Wikipedia: CC BY-SA,
others copyrighted, e.g. Britannica, Tripadvisor, Zhihu) and are used only for research under the EU text and data
mining exception (§42h UrhG): public pages only, no usernames stored, not for redistribution.
**LLM answers** are pure AI output and generally not protected by copyright.

## Related sources

* Course: LP Capstone Project WS 2026, University of Vienna (Moodle, slide sets 1–8)
* Reference papers: "Whose city is it? Mapping perceived urban livability with citizen-guided AI", and the COSIT 2026 paper on perspectives (Vienna)
