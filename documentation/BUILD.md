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

## 2. Generate decks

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

## 3. Quality gates

```bash
python qa_validate.py     # structure: reload, XML, size, hyperlinks, hidden, timing
python qa_math.py         # exact-arithmetic recomputation of authored answers
python hm_docs.py         # refresh SYLLABUS_PROGRESS / QA reports / tracker
```

Expected: `qa_validate` reports every deck OK; `qa_math` reports 0 failures.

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
