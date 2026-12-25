# Build & QA guide

## 1. Environment

```bash
pip install python-pptx lxml
# optional renderer for visual QA:
apt-get install -y libreoffice fonts-beng
```

Python 3.11+ is sufficient. `sympy` and `matplotlib` are NOT used (both native builds
segfault in this container); maths verification uses `fractions`/`math` and diagrams
are drawn with Pillow (`hm_figs.py`).

## 2. Refresh the board question banks (optional, needs network)

```bash
cd python_scripts
python fetch_board.py    # -> ../verified_board_questions/raw.json (720 MCQ + 72 CQ)
```

The fetcher only stores what the public source prints. Curation is a separate,
manual step: `content/board.py`, `content/board_2025.py` and `content/board_cq.py`
hold the items that were actually ingested, re-solved and classified by chapter.

## 3. Generate decks

```bash
cd python_scripts
python hm_figs.py        # render diagrams -> ../diagrams
python hm_run.py all      # 15 chapters x 2 editions = 30 files
python hm_index.py        # 2 master index files
```

Outputs go to `../bangla_edition/` and `../english_edition/`.

Single chapter:

```bash
python hm_run.py 3
```

## 4. Quality gates

```bash
python qa_validate.py     # structure: reload, XML, bounds, hyperlinks, hidden, timing
python qa_math.py         # exact-arithmetic recomputation of authored answers
python qa_content.py      # provenance, answer/option consistency, duplicates
python hm_docs.py         # refresh SYLLABUS_PROGRESS / QA reports / tracker
```

Expected: every deck OK, 0 failed maths checks, 0 content problems and 0 duplicates.

`qa_validate.py` asserts, per deck: every shape lies inside the slide, every hidden
solution slide carries a Hide Solution button, every hidden slide is reachable from a
visible slide, every solution button links to a hidden slide, and every `hlinkClick`
relationship id resolves.

## 4. Visual QA (optional)

```bash
export LD_LIBRARY_PATH=/usr/lib/libreoffice/program
soffice -env:UserInstallation=file:///tmp/lo_qa --headless \
        --convert-to pdf --outdir /tmp/qa ../bangla_edition/HigherMath_Ch01_Bangla.pptx
```

A deck with hidden solution slides exports **visible-slide count** pages (e.g. 47
slides − 16 hidden = 31 PDF pages). This is the proof that solutions stay hidden
in normal navigation.

## 5. How content is defined

Each `content/chNN.py` exposes a `CHAPTER` dict:

```python
CHAPTER = {
  "num": 8, "num_bn": "৮", "num_en": "8",
  "title": {"bn": "...", "en": "..."},
  "pages": {"bn": "...", "en": "..."},
  "objectives": {"bn": [...], "en": [...]},
  "concepts": [{"title": {...}, "points": {"bn": [...], "en": [...]}}],
  "formulas": {"bn": [(name, expr), ...], "en": [...]},
  "examples": [{"title": {...}, "statement": {...}, "given": {...},
                "ask": {...}, "std": {"bn": {"steps": [...], "answer": "..."},
                                      "en": {...}},
                "fast": {...} }],
  "exercises": [...],
  "mcqs": [{"question": {...}, "options": {"bn": [...], "en": [...]},
            "answer": {...}, "solve": {...}}],
  "cqs": [{"statement": {...}, "std": {...}}],
  "alerts": {"bn": [(title, text), ...], "en": [...]},
  "revision": {"bn": [...], "en": [...]},
  "stats": {"bn": [...], "en": [...]},
}
```

Optional `figures` (list of `{title, img, caption}`) and `mcqs` entries with a `source`
dict (see `content/board.py`) are merged in by `content/__init__.py`.

`hm_build.emit()` turns the dict into slides for one language. Add a chapter by
creating `content/chNN.py`, importing it in `content/__init__.py`, and adding it
to `CHAPTERS`.
