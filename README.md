# Whose City Is It? – Beijing, China

LLM-generated vs. human-written descriptions of **Beijing, China** from 16 perspectives.
LP Capstone Project, Department of Geography and Regional Research, University of Vienna, WS 2026/27.

* **Author:** Mattis Englisch
* **Lecturers:** Mina Karimi, Mariana Vallejo Velazquez
* **Reference method:** *Perspective-Dependent Representation of Urban Regions in Foundation Models* (COSIT 2026, Vienna case study)
* **Full decision history:** [`PROJECT_LOG.md`](PROJECT_LOG.md)

**In short:** 1,440 LLM descriptions (5 models, 18 configurations, 16 perspectives, 5 iterations) and 118 human texts
(15 sources, English, Chinese and one Malay text). For each one we extract place names and named entities (GLiNER) and geocode the places (Nominatim + manual fixes).
Then we compare the texts through a **spatial signature** (KDE maps), a **semantic signature** (Jaccard index of places/entities,
cosine similarity of `text-embedding-3-large` embeddings) and **AI–human alignment**.

---

## Using the data and results (for classmates)

| I want … | Use |
|---|---|
| the LLM descriptions with their place names and entities | `data/llm/descriptions/llm_descriptions_clean.csv` + `data/llm/place_names/places_extracted.csv` + `data/llm/named_entities/named_entities_extracted.csv` (join on `run_id`) |
| geocoded places (WGS84 lat/lon) | `data/llm/place_names/places_geocoded.csv`, `data/human/place_names/places_geocoded_human.csv` |
| normalised name sets for Jaccard | `data/llm/names_for_jaccard.csv`, `data/human/names_human_for_jaccard.csv` (column `key` = normalised name, `kind` = place / entity) |
| embeddings (no API needed) | `data/llm/embeddings/text3_embeddings.npy` (1,440 × 3,072) and `data/human/embeddings/text3_embeddings_human.npy` (118 × 3,072); the row order is given by the `*_metadata*.csv` next to them |
| the numbers behind any figure | the `.csv` with the same name next to every `.png` in `results/` |
| token usage per configuration | `data/llm/token_usage_by_configuration.csv` |

**Configuration labels** used everywhere: `GPT-5.5 t=0 … t=1.5` (temperature, reasoning none), `GPT-5.5 low/medium/high/xhigh`,
`Claude low/medium/high/xhigh` (Claude Opus 4.8), `Gemini minimal/low/medium/high` (Gemini 3.5 Flash), `Mistral` (Mistral Large 3), `Sonar` (Sonar Reasoning Pro).
**Perspective labels:** the 16 perspectives of the course prompt, shortened (e.g. `older adult (65+)`, `recent immigrant (<5 y)`).

---

## Repository structure

Follows the structure proposed in slide set 11.

```
├── README.md, PROJECT_LOG.md, requirements.txt
├── 01_llm_data_collection.ipynb   … 07_result_series.ipynb   (run order, see below)
├── ner_tools.py, gliner_worker.py                            (extraction helpers used by 04–06)
├── data/
│   ├── llm/
│   │   ├── raw/                  raw API answers (one row per call), Moodle Excel, token probe, error log, archive/ (old runs, not used)
│   │   ├── descriptions/         cleaned descriptions (1,440) + preprocessing summary
│   │   ├── place_names/          places per description/iteration (extracted, cleaned, normalised), geocoded places with coordinates, review files
│   │   ├── named_entities/       named entities per description/iteration (cleaned, normalised)
│   │   ├── embeddings/           text-embedding-3-large vectors + metadata
│   │   ├── names_for_jaccard.csv, extraction_raw_gliner.csv, names_cut_off.csv, token_usage_by_configuration.csv
│   ├── human/
│   │   ├── raw/                  collected texts: websites/, blogs/, forums/ (CSV + combined TXT), sources_log.csv, perspective_coding.csv
│   │   ├── descriptions/         cleaned texts (118) and English versions (Chinese texts translated with DeepL)
│   │   ├── place_names/          places per text (extracted, normalised), geocoded with coordinates
│   │   ├── named_entities/       named entities per text
│   │   ├── embeddings/           text-embedding-3-large vectors + metadata
│   │   └── names_human_for_jaccard.csv, extraction_raw_gliner_human.csv
│   └── reference/                Beijing boundary (GeoJSON), geocode cache, manual geocode fixes, place aliases, entity whitelist
├── results/
│   ├── spatial_signature/
│   │   ├── llm/                  112 KDE maps: A_gpt55_temperature/ (4 temperatures × 16), B_models_medium/ (3 models × 16), overviews, kde_summary.csv
│   │   ├── human/kde_maps/       KDE maps for all human texts, per source group and per perspective (min-data rule)
│   │   └── presentation_figures/
│   └── semantic_signature/
│       ├── llm/
│       │   ├── cross_perspective_jaccard_index/        18 grouped bar charts (places + entities), one per configuration
│       │   ├── cross_perspective_cosine_similarity/    18 heatmaps 16×16, one per configuration
│       │   ├── cross_configuration_cosine_similarity/  16 heatmaps 18×18, one per perspective
│       │   └── aggregated/       summary matrices over all configurations/perspectives, stability, Jaccard matrices in the lecturers' format
│       ├── human/                2 matrices 15×15 sources (Jaccard places, Jaccard entities)
│       ├── llm_human/
│       │   ├── jaccard_index/    32 heatmaps 18×15 sources (16 place_*, 16 entity_*)
│       │   ├── cosine_similarity/ 16 heatmaps 18×15 sources
│       │   ├── aggregated/       LLM vs. all humans / source groups / matched perspective, by model, matching gain
│       │   └── llm_human_by_source_long.csv  (all 48 matrices in one long table)
│       └── human_human/          1 heatmap 15×15 sources (cosine) + aggregated/ (by source group and perspective)
└── presentations/                progress presentations (17 Nov, 1 Dec, 15 Dec 2026)
```

Not in the repository (see `.gitignore`): API keys (`*.env`), the per-text embedding cache (`data/cache/`), local package installs, the lecturers' base code.

---

## Data

### LLM-generated descriptions

Prompt and perspectives exactly as in the course notebook `perspectives_prompt.ipynb` with `city_name = "Beijing, China"`, accessed through the u:ai API.
18 configurations × 16 perspectives × 5 iterations = **1,440 descriptions**. Token limits were raised after a token probe so that reasoning models finish their answers (details in `PROJECT_LOG.md`, 29 Oct and 4 Nov).

| Model | Configurations | Max. tokens | Calls | Completion tokens |
|---|---|---|---|---|
| GPT-5.5 | temperature 0, 0.5, 1, 1.5 (reasoning none) | 500 | 320 | 160,000 |
| GPT-5.5 | reasoning low / medium / high / xhigh | 500 / 1,000 / 3,000 / 3,000 | 320 | 452,975 |
| Claude Opus 4.8 | reasoning low / medium / high / xhigh | 500 / 1,500 / 2,500 / 2,500 | 320 | 378,077 |
| Gemini 3.5 Flash | reasoning minimal / low / medium / high | 1,500 / 4,000 / 4,000 / 4,000 | 320 | 639,703 |
| Mistral Large 3 | default | 500 | 80 | 40,000 |
| Sonar Reasoning Pro | default | 1,700 | 80 | 86,569 |
| **Total** | **18** | | **1,440** | **1,757,324** (+ 472,800 prompt tokens) |

Per-configuration values: `data/llm/token_usage_by_configuration.csv`.

### Human-generated descriptions

118 texts from 15 sources, collected 27 Oct – 9 Nov 2026. Every source with its URL, access date, method and status (including sources without access) is in
`data/human/raw/sources_log.csv`; the evidence-based perspective of each text is in `data/human/raw/perspective_coding.csv`.

| Group | Source | Texts | Language | Link |
|---|---|---|---|---|
| Encyclopedias & guides | Wikipedia | 1 | en | https://en.wikipedia.org/wiki/Beijing |
| | Wikipedia (Chinese) | 1 | zh | https://zh.wikipedia.org/wiki/北京市 |
| | Baidu Baike | 1 | zh | https://baike.baidu.com/item/北京市 |
| | Wikivoyage | 1 | en | https://en.wikivoyage.org/wiki/Beijing |
| | Wikitravel | 1 | en | https://wikitravel.org/en/Beijing |
| | Britannica | 1 | en | https://www.britannica.com/place/Beijing |
| | visitBeijing (official tourism site) | 1 | en | https://english.visitbeijing.com.cn/article/47ONCt6Evfq |
| | Beijing government (invest.beijing.gov.cn) | 1 | en | https://invest.beijing.gov.cn/english/Choose/Under/Overview/202509/t20250912_4200545.html |
| Forums (English) | Reddit (r/beijing, r/China, r/chinalife …) | 16 threads | en | URLs in `data/human/raw/forums/reddit_posts.csv` |
| | Tripadvisor Beijing forum | 13 threads | en | URLs in `data/human/raw/forums/tripadvisor_posts.csv` |
| Forums (Chinese) | Zhihu | 12 answers | zh | URLs in `data/human/raw/forums/zhihu_answers.csv` |
| | Douban | 11 notes | zh | URLs in `data/human/raw/forums/douban_notes.csv` |
| Blogs & magazines | Beijing Kids family profiles | 34 | en | https://www.beijing-kids.com (URLs in `beijingkids_family_profiles.csv`) |
| | Study-abroad blogs | 13 | en | URLs in `data/human/raw/blogs/student_blogs.csv` |
| | Perspective blogs/articles | 11 | en | URLs in `data/human/raw/blogs/perspective_blogs.csv` |

A Reddit or Tripadvisor thread with all its replies counts as one text. No usernames are stored.

---

## Methods (short)

The methods follow the reference paper and the course slides; only the implementation choices are listed here.

1. **Preprocessing (03):** removal of citation markers, markdown, LaTeX, website leftovers, URLs, e-mails and phone numbers. Incomplete final sentences are kept; only names cut off at the very end of an answer (and found nowhere else) are dropped. The 26 non-English texts (25 Chinese, 1 Malay) are translated to English with DeepL (originals kept).
2. **Extraction (04):** GLiNER `urchade/gliner_medium-v2.1`, threshold 0.5, labels for places and for named entities (cultural, social and everyday references). This offline method was allowed by the lecturers after the API credit was used up. Same pipeline for LLM and human texts.
3. **Cleaning and normalisation (04/05):** alias table (`data/reference/place_aliases.csv`, e.g. *Forbidden City = Palace Museum*), entity whitelist for culture-specific terms, case/whitespace normalisation into the `key` column.
4. **Geocoding (04):** Nominatim with manual corrections in `data/reference/geocode_manual.csv`. Only points inside the Beijing municipality boundary enter the KDE. Areas (districts, the city itself) and non-point features are left out.
5. **Spatial signature (04):** weighted KDE (weight = mention frequency), **EPSG:32650 (WGS 84 / UTM 50N)**, bandwidth 2 km, 250 m cells. Main maps ±25 km around the Forbidden City, inset = municipality. Analysis A = GPT-5.5 temperatures, B = GPT-5.5 / Claude / Gemini at medium.
6. **Semantic signature (05, 07):** Jaccard index on the normalised name sets (mean of the 10 iteration pairs), cosine similarity of `text-embedding-3-large` embeddings (long texts chunked and length-weighted). Cross-perspective: diagonal = mean of 10 pairs, off-diagonal = mean of 25 pairs.
7. **AI–human alignment (06, 07):** Jaccard and cosine between each LLM description and each human text. Per source, the value is the mean over the 5 iterations × all texts of that source. Human–human: mean over all text pairs of two sources. The diagonal is the mean of the distinct pairs within the source, or 1.00 for single-text sources.

---

## Reproducing

**Run order:** `01_llm_data_collection` → `02_human_data_collection` → `03_preprocessing` → `04_spatial_signature` → `05_semantic_signature` → `06_ai_human_alignment` → `07_result_series`.

Run every notebook from the repository root. Python 3.11+, `pip install -r requirements.txt` (`07` needs only numpy, pandas and matplotlib).
API credentials (u:ai `CLIENT_ID`/`CLIENT_SECRET`, DeepL, `OPENAI_API_KEY`) are read from environment variables or entered with `getpass` and are **never stored in the repository**.
Every API step has a `RUN_...` switch and cached results, so notebooks 03–07 run without credentials.

---

## Licence and use

Course work. **LLM answers** are AI output. **Human texts** come from third-party websites (Wikipedia: CC BY-SA; others are copyrighted, e.g. Britannica, Tripadvisor, Zhihu, Douban, Reddit).
They are included only for research and teaching within this course, under the EU text and data mining exception (§ 42h UrhG). Do not redistribute them outside the course; cite the original URLs.
