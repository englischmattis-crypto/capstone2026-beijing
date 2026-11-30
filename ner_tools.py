"""Shared helpers for the Beijing capstone notebooks (extraction, counting, name cleaning).
Same settings as in beijing_spatial_signature.ipynb (sections 4, 6b, 8), kept in one file so the semantic
notebook extracts and cleans names exactly the same way."""
import json
import re
import time
import unicodedata
from collections import Counter

# ------------------------------------------------------------------ GLiNER (offline extraction)
GLINER = {"model": "urchade/gliner_medium-v2.1", "threshold": 0.5, "chunk_words": 200}
PLACE_LABELS = ["district or neighborhood", "street or hutong", "landmark or monument", "park, lake or mountain",
                "building or venue", "subway station", "restaurant, cafe, bar or market", "shopping mall or shop",
                "school or university", "religious building", "city", "country"]
ENTITY_LABELS = ["person", "organization", "company or brand", "event or festival", "food or dish", "religion",
                 "ethnic group", "language", "cultural work", "tradition or custom"]
GENERIC = {"i", "me", "my", "we", "us", "you", "people", "person", "single person", "family", "friends", "dishes",
           "food", "foods", "restaurant", "restaurants", "city", "neighborhood", "neighbourhood", "dinner", "lunch",
           "breakfast", "drinks", "snacks", "vegetables", "meals", "weekends", "weekend", "beijingers", "locals",
           "chinese people", "foreigners", "expats", "tourists", "festivals", "language", "languages", "familiar food",
           "religion", "prayer", "he", "she", "they", "it", "him", "her", "them", "mom", "mum", "dad", "mother", "father",
           "wife", "husband", "son", "daughter", "kids", "children", "church", "temple", "mosque"}
GENERIC_PLURAL = re.compile(r"\b(?:restaurants|shops|stores|cafes|cafés|bars|markets|malls|places|areas|districts|"
                            r"neighborhoods|neighbourhoods|streets|hutongs|temples|churches|mosques|parks|stations|"
                            r"campuses|universities|schools|eateries|stalls|spots)$")
POSSESSIVE = re.compile(r"^(?:my|our|his|her|their|your)\b", re.I)


def chunk_text(text, max_words=GLINER["chunk_words"]):
    out, cur = [], []
    for s in re.split(r"(?<=[.!?])\s+|\n+", text):
        if cur and len(" ".join(cur + [s]).split()) > max_words:
            out.append(" ".join(cur)); cur = []
        if s.strip():
            cur.append(s)
    if cur:
        out.append(" ".join(cur))
    return out


def keep_place(name):
    return bool(re.search(r"[A-Z0-9]", name)) and name.lower() not in GENERIC and len(name) > 1 \
        and not POSSESSIVE.match(name) and not GENERIC_PLURAL.search(name)


def keep_entity(name, label):
    if name.lower() in GENERIC or len(name) < 2 or POSSESSIVE.match(name):
        return False
    if label in ("person", "organization", "company or brand", "cultural work") and not re.search(r"[A-Z]", name):
        return False
    return True


def gliner_extract(model, text):
    """-> places, named_entities, spans (label + score)."""
    spans = []
    for c in chunk_text(text):
        spans += model.predict_entities(c, PLACE_LABELS + ENTITY_LABELS, threshold=GLINER["threshold"])
    places = list(dict.fromkeys(s["text"].strip() for s in spans
                                if s["label"] in PLACE_LABELS and keep_place(s["text"].strip())))
    ents = [s["text"].strip() for s in spans if s["label"] in ENTITY_LABELS and keep_entity(s["text"].strip(), s["label"])]
    ents = [e for e in dict.fromkeys(ents) if e not in places]
    raw = [{"text": s["text"], "label": s["label"], "score": round(float(s["score"]), 3)} for s in spans]
    return places, ents, raw


# ------------------------------------------------------------------ GPT-5.5 via u:ai (same prompt as the spatial notebook)
EXTRACTOR = {"model": "gpt-5.5", "reasoning_effort": "none", "temperature": 0.0, "max_tokens": 2000}
EXTRACTION_PROMPT = """You are annotating a description of {city} for a research project on how people perceive the city.

Extract two lists from the text below.

1. "places": every named geographic place mentioned in the text, for example districts, neighborhoods, streets,
hutongs, squares, parks, landmarks, buildings, temples, churches, mosques, museums, palaces, university campuses and
schools, named restaurants, cafes, bars, markets, malls and shops, subway lines and stations, airports, rivers, lakes,
mountains, towns, cities and countries. Include the city and the country themselves if they are mentioned.
Do not include generic references without a name (for example "a small park", "the subway", "my office").

2. "named_entities": all other named entities in the text, for example people, organisations and institutions,
companies and brands, events and festivals, traditions and customs, dishes and foods, cultural works, religions,
languages and other named things of everyday life. Exclude geographic place entities (they belong to "places").

Rules:
- Copy every name exactly as it is written in the text (same spelling, same language, same script). Do not translate.
- List each distinct name only once, even if it appears several times.
- Only list names that appear in the text.

Return only JSON in exactly this form, with no other text:
{{"places": ["...", "..."], "named_entities": ["...", "..."]}}

Text:
\"\"\"
{text}
\"\"\""""
PRICE_EUR_PER_M = {"gpt-5.5": (2.47, 19.74)}     # rough estimate, same as the other notebooks


def build_extraction_payload(text, city="Beijing, China"):
    return {"model": EXTRACTOR["model"],
            "messages": [{"role": "user", "content": EXTRACTION_PROMPT.format(city=city, text=text)}],
            "maxTokens": int(EXTRACTOR["max_tokens"]), "reasoningEffort": EXTRACTOR["reasoning_effort"],
            "temperature": float(EXTRACTOR["temperature"])}


def call_llm(payload, endpoint, headers, max_retries=3, timeout=120):
    import requests
    for attempt in range(1, max_retries + 1):
        try:
            r = requests.post(endpoint, headers=headers, json=payload, timeout=timeout)
            if r.status_code in (429, 500, 502, 503, 504):
                raise requests.HTTPError(f"HTTP {r.status_code}: {r.text[:200]}")
            r.raise_for_status()
            return r.json()["data"]
        except (requests.Timeout, requests.ConnectionError, requests.HTTPError) as e:
            if isinstance(e, requests.HTTPError) and e.response is not None \
                    and 400 <= e.response.status_code < 500 and e.response.status_code != 429:
                raise
            if attempt == max_retries:
                raise
            time.sleep(5 * attempt)


def parse_extraction(raw):
    if not isinstance(raw, str):
        raise ValueError("empty answer")
    s = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw.strip())
    if not s.startswith("{"):
        m = re.search(r"\{.*\}", s, flags=re.S)
        if not m:
            raise ValueError("no JSON object in answer")
        s = m.group(0)
    obj = json.loads(s)
    clean = lambda xs: list(dict.fromkeys(str(x).strip() for x in (xs or []) if str(x).strip()))
    return clean(obj.get("places")), clean(obj.get("named_entities"))


# ------------------------------------------------------------------ counting and cut-off names
CJK = re.compile(r"[㐀-鿿]")


def complete_end(text):
    t = text.rstrip()
    if t[-1:] in '.!?"”。！？':
        return len(t)
    ends = [m.end() for m in re.finditer(r'[.!?。！？]["”)]?(?=\s|$)', t)]
    return ends[-1] if ends else len(t)


def count_mentions(text, names):
    """-> {name: count} (longest names first, a text span is counted only once)."""
    taken = [False] * len(text)
    out = {}
    for name in sorted(set(names), key=len, reverse=True):
        pat = re.escape(name) if CJK.search(name) else rf"(?<!\w){re.escape(name)}(?!\w)"
        flags = 0 if re.search(pat, text) else re.IGNORECASE
        n = 0
        for m in re.finditer(pat, text, flags=flags):
            if any(taken[m.start():m.end()]):
                continue
            for i in range(m.start(), m.end()):
                taken[i] = True
            n += 1
        out[name] = max(n, 1)
    return out


def cut_at_end(text, names, corpus_names):
    """Names that occur only in the cut-off end of an incomplete text and in no other text (e.g. "Hujial")."""
    t = text.rstrip()
    if complete_end(t) >= len(t):
        return set()
    out = set()
    for n in names:
        ends = [m.end() for m in re.finditer(re.escape(n), t, flags=re.I)]
        if ends and all(e >= len(t) for e in ends) and corpus_names[n.lower()] <= 1:
            out.add(n)
    return out


# ------------------------------------------------------------------ name cleaning
def base_clean(name):
    n = unicodedata.normalize("NFKC", str(name))
    n = n.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    n = re.sub(r"\s+", " ", n).strip(" \"'.,;:")
    n = re.sub(r"^the\s+", "", n, flags=re.I)
    n = re.sub(r"\s*\((?:[A-Z0-9&.\- ]{2,10})\)$", "", n)
    return n.strip()


def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))
