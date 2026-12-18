# Whose City Is It? Beijing, China

Capstone project (LP Capstone Project, Department of Geography and Regional Research, University of Vienna, WS 2026/27).
Lecturers: Mina Karimi, Mariana Vallejo Velazquez. Author: Mattis Englisch.

The project compares how LLMs and people describe Beijing from 16 perspectives (e.g. first-time tourist,
Muslim resident, child). I generated 1,440 LLM descriptions (5 models, 18 configurations, 16 perspectives,
5 iterations) and collected 118 human texts from 15 sources. From all texts I extracted place names and named
entities with GLiNER and geocoded the places with Nominatim. The texts are compared with

* a spatial signature (KDE maps of the mentioned places),
* a semantic signature (Jaccard index of places and entities, cosine similarity of text embeddings),
* the AI-human alignment (the same measures between LLM and human texts).

All decisions and problems are documented in `PROJECT_LOG.md`.

## Files for classmates

If you only want to use the data or the results:

* LLM descriptions: `data/llm/descriptions/llm_descriptions_clean.csv`, with the place names in
  `data/llm/place_names/places_extracted.csv` and the named entities in
  `data/llm/named_entities/named_entities_extracted.csv` (join on `run_id`)
* geocoded places (lat/lon in WGS 84, EPSG:4326): `data/llm/place_names/places_geocoded.csv` and
  `data/human/place_names/places_geocoded_human.csv`
* cleaned name sets for Jaccard: `data/llm/names_for_jaccard.csv` and `data/human/names_human_for_jaccard.csv`
  (`key` = cleaned name, `kind` = place or entity)
* embeddings (text-embedding-3-large, 3,072 dimensions): `data/llm/embeddings/text3_embeddings.npy` (1,440 rows) and
  `data/human/embeddings/text3_embeddings_human.npy` (118 rows). The row order is in the metadata csv next to them.
* the numbers behind a figure: every `.png` in `results/` has a `.csv` with the same name
* token usage per configuration: `data/llm/token_usage_by_configuration.csv`

Configuration names: `GPT-5.5 t=0` to `t=1.5` (temperature, reasoning none), `GPT-5.5 low/medium/high/xhigh`,
`Claude low/medium/high/xhigh` (Claude Opus 4.8), `Gemini minimal/low/medium/high` (Gemini 3.5 Flash),
`Mistral` (Mistral Large 3) and `Sonar` (Sonar Reasoning Pro).

## Structure

The structure follows slide set 11.

* `01_llm_data_collection.ipynb` to `07_result_series.ipynb`: notebooks in the order they are run
* `data/llm/`
  * `raw/`: API answers (one row per call), Moodle Excel file, token probe, error log, `archive/` (old runs with too small token limits, not used)
  * `descriptions/`: cleaned descriptions
  * `place_names/`, `named_entities/`: extracted names, geocoded places, review files
  * `embeddings/`: embeddings and metadata
  * `extraction_raw_gliner.csv` (GLiNER output), `names_for_jaccard.csv`, `names_cut_off.csv`, `token_usage_by_configuration.csv`
* `data/human/`
  * `raw/`: collected texts (`websites/`, `blogs/`, `forums/`), `sources_log.csv`, `perspective_coding.csv`
  * `descriptions/`: cleaned texts and the English versions (Chinese and Malay texts translated with DeepL)
  * `place_names/`, `named_entities/`, `embeddings/`, `extraction_raw_gliner_human.csv`, `names_human_for_jaccard.csv`
* `data/reference/`: Beijing boundary (GeoJSON), geocode cache, manual geocode fixes, place aliases, entity whitelist
* `results/spatial_signature/`
  * `llm/`: KDE maps for analysis A (`A_gpt55_temperature/`, 4 temperatures x 16 perspectives) and B
    (`B_models_medium/`, 3 models x 16 perspectives), overviews, `kde_summary.csv`
  * `human/kde_maps/`: KDE maps of the human texts per source group and per perspective
  * `presentation_figures/`: map pairs used in the presentations
* `results/semantic_signature/`
  * `llm/`: Jaccard bar charts per configuration, cosine heatmaps per configuration and per perspective,
    `aggregated/` (means over all configurations or perspectives, stability, Jaccard tables in the course format)
  * `human/`: Jaccard between the human sources
  * `llm_human/`: LLM vs. human per perspective (Jaccard and cosine), `aggregated/` (per configuration, per model, matching gain)
  * `human_human/`: cosine between the human sources, `aggregated/`
* `presentations/`: progress presentations (17 Nov, 1 Dec, 15 Dec)

Not on GitHub: API keys, the embedding cache (`data/cache/`) and the course base codes.

## Data

### LLM descriptions

Prompt and perspectives are the same as in the course notebook `perspectives_prompt.ipynb`, only with
`city_name = "Beijing, China"`. All calls went through the u:ai API. 18 configurations x 16 perspectives x
5 iterations = 1,440 descriptions. I raised the token limits for the reasoning settings after a token probe, because
many answers were cut off or empty (see the log, 29 Oct and 4 Nov).

| Model | Configurations | Max. tokens | Calls | Completion tokens |
|---|---|---|---|---|
| GPT-5.5 | temperature 0, 0.5, 1, 1.5 (reasoning none) | 500 | 320 | 160,000 |
| GPT-5.5 | reasoning low, medium, high, xhigh | 500, 1,000, 3,000, 3,000 | 320 | 452,975 |
| Claude Opus 4.8 | reasoning low, medium, high, xhigh | 500, 1,500, 2,500, 2,500 | 320 | 378,077 |
| Gemini 3.5 Flash | reasoning minimal, low, medium, high | 1,500, 4,000, 4,000, 4,000 | 320 | 639,703 |
| Mistral Large 3 | default | 500 | 80 | 40,000 |
| Sonar Reasoning Pro | default | 1,700 | 80 | 86,569 |
| Total | 18 | | 1,440 | 1,757,324 |

Prompt tokens: 472,800 in total.

### Human texts

118 texts from 15 sources, collected from 27 Oct to 9 Nov 2026. `data/human/raw/sources_log.csv` has every source with
URL, access date and method, also the sources I could not access. The perspective of each text (and whether it is
stated by the author or only implied) is in `data/human/raw/perspective_coding.csv`.

| Group | Source | Texts | Language | Link |
|---|---|---|---|---|
| Encyclopedias and guides | Wikipedia | 1 | en | https://en.wikipedia.org/wiki/Beijing |
| | Wikipedia (Chinese) | 1 | zh | https://zh.wikipedia.org/wiki/北京市 |
| | Baidu Baike | 1 | zh | https://baike.baidu.com/item/北京市 |
| | Wikivoyage | 1 | en | https://en.wikivoyage.org/wiki/Beijing |
| | Wikitravel | 1 | en | https://wikitravel.org/en/Beijing |
| | Britannica | 1 | en | https://www.britannica.com/place/Beijing |
| | visitBeijing (official tourism site) | 1 | en | https://english.visitbeijing.com.cn/article/47ONCt6Evfq |
| | Beijing government (invest.beijing.gov.cn) | 1 | en | https://invest.beijing.gov.cn/english/Choose/Under/Overview/202509/t20250912_4200545.html |
| Forums (English) | Reddit | 16 threads | en | URLs in `data/human/raw/forums/reddit_posts.csv` |
| | Tripadvisor Beijing forum | 13 threads | en | URLs in `data/human/raw/forums/tripadvisor_posts.csv` |
| Forums (Chinese) | Zhihu | 12 answers | zh | URLs in `data/human/raw/forums/zhihu_answers.csv` |
| | Douban | 11 notes | zh | URLs in `data/human/raw/forums/douban_notes.csv` |
| Blogs and magazines | Beijing Kids family profiles | 34 | en | URLs in `data/human/raw/blogs/beijingkids_family_profiles.csv` |
| | Study-abroad blogs | 13 | en | URLs in `data/human/raw/blogs/student_blogs.csv` |
| | Blogs for missing perspectives | 11 | en, ms | URLs in `data/human/raw/blogs/perspective_blogs.csv` |

A forum thread with all its replies counts as one text. No usernames are stored.

## Methods

The methods follow the course slides and the Vienna paper (Perspective-Dependent Representation of Urban Regions in
Foundation Models, COSIT 2026). Here are only my implementation choices.

1. Preprocessing (03): citation markers, markdown, LaTeX, website leftovers, URLs, e-mails and phone numbers are
   removed. Cut-off last sentences are kept. The 26 non-English texts (25 Chinese, 1 Malay) were translated to
   English with DeepL, the originals are kept.
2. Extraction (04): GLiNER `urchade/gliner_medium-v2.1`, threshold 0.5, own labels for places and named entities.
   The lecturers allowed this offline method after my API credit was used up. Same method for LLM and human texts.
3. Cleaning (04, 05): alias table for places (`data/reference/place_aliases.csv`, e.g. Palace Museum = Forbidden City),
   whitelist for Chinese terms like jianbing (`data/reference/entity_whitelist.csv`), Beijing and China removed.
4. Geocoding (04): Nominatim with some manual fixes (`data/reference/geocode_manual.csv`). Only points inside the
   Beijing municipality are used. Districts, the whole city, subway lines and ring roads have no single point and are
   left out.
5. Spatial signature (04): weighted KDE (weight = number of mentions) in EPSG:32650 (WGS 84 / UTM zone 50N),
   bandwidth 2 km, 250 m cells. The maps show 25 km around the Forbidden City, the small map shows the whole
   municipality. Analysis A = GPT-5.5 temperatures, B = GPT-5.5, Claude and Gemini with medium reasoning.
6. Semantic signature (05, 07): Jaccard index of the name sets (mean of the 10 iteration pairs) and cosine similarity
   of `text-embedding-3-large` embeddings (long texts split into chunks, weighted mean). Between two groups the mean
   of the 25 pairs, on the diagonal the mean of the 10 pairs.
7. AI-human alignment (06, 07): Jaccard and cosine between every LLM description and every human text. The value of
   a source is the mean over the 5 iterations and all texts of that source.

## Running the notebooks

Order: 01, 02, 03, 04, 05, 06, 07. Run them from the repository folder.

```
conda activate geo
pip install -r requirements.txt
jupyter notebook
```

API keys (u:ai `CLIENT_ID` and `CLIENT_SECRET`, `DEEPL_AUTH_KEY`, `OPENAI_API_KEY`) are read from environment variables
or typed in when the notebook asks. They are not saved in the repository. The API results are saved, so notebooks 03
to 07 run without any key (GLiNER and the embeddings are only needed again if texts change).

## Use of the texts

The LLM answers are AI output. The human texts come from other websites (Wikipedia is CC BY-SA, the others are
copyrighted, e.g. Britannica, Tripadvisor, Zhihu, Douban, Reddit). They are only included for this course project.
Please do not share them outside the course and cite the original URLs.
