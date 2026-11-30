"""GLiNER extraction in its own Python process (called by beijing_semantic_signature.ipynb, section 3).
PyTorch is loaded only here, never in the notebook kernel -> no OpenMP conflict with numpy/matplotlib on Windows.
Usage: python gliner_worker.py <todo.csv> <raw.csv>"""
import json
import os
import sys
import time
from datetime import datetime

import pandas as pd

import ner_tools as nt

todo_csv, raw_csv = sys.argv[1], sys.argv[2]
todo = pd.read_csv(todo_csv)
from gliner import GLiNER                      # loads PyTorch (only in this process)
model = GLiNER.from_pretrained(nt.GLINER["model"])
settings = json.dumps({**nt.GLINER, "place_labels": nt.PLACE_LABELS, "entity_labels": nt.ENTITY_LABELS})
cols = ["run_id", "text_key", "max_tokens", "analysis", "model", "reasoning_effort", "temperature",
        "perspective_id", "perspective", "repetition"]
t_start = time.time()
for i, r in enumerate(todo.to_dict("records"), start=1):
    t0 = time.time()
    places, ents, spans = nt.gliner_extract(model, r["text_clean"])
    row = {**{c: r[c] for c in cols}, "extractor_model": nt.GLINER["model"], "extractor_settings": settings,
           "response_raw": json.dumps(spans, ensure_ascii=False),
           "places_json": json.dumps(places, ensure_ascii=False),
           "named_entities_json": json.dumps(ents, ensure_ascii=False),
           "parse_ok": True, "parse_error": "", "prompt_tokens": None, "completion_tokens": None,
           "duration_s": round(time.time() - t0, 1), "timestamp": datetime.now().isoformat(timespec="seconds")}
    pd.DataFrame([row]).to_csv(raw_csv, mode="a", index=False, header=not os.path.exists(raw_csv), encoding="utf-8")
    if i % 25 == 0 or i == len(todo):
        left = (time.time() - t_start) / i * (len(todo) - i) / 60
        print(f"  [{i}/{len(todo)}] ~{left:.0f} min left", flush=True)
