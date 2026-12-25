import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import CHAPTERS
from hm_build import build_all
only = None
if len(sys.argv) > 1 and sys.argv[1] != 'all':
    only = {int(x) for x in sys.argv[1].split(',')}
made = build_all(CHAPTERS, only=only)
print("TOTAL DECKS:", len(made)*2)
