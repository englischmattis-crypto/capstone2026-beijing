# capstone-beijing
LLM-generated vs. human descriptions of Beijing, China, from 16 perspectives. Capstone Project, University of Vienna (WS 2026/27).

## Structure
* `beijing_perspectives_iteration.ipynb` – LLM data collection (5 models, 18 settings, 1,440 calls) + Moodle export
* `beijing_llm_descriptions.csv` – raw LLM answers (`*_ARCHIVE.csv`: old runs with too-small token limits, not used)
* `beijing_human_data_collection.ipynb` – human data: websites, Chinese Wikipedia, blogs (+ notes on forums)
* `Beijing descriptions/` – collected human texts (websites, blogs, forums) + `sources_log.csv`
* `beijing_preprocessing.ipynb` → `preprocessed/` – cleaned LLM answers and human texts (raw files unchanged)
* `PROJECT_LOG.md` – what was changed, tried and why, plus open tasks
