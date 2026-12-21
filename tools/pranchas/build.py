"""Gera as pranchas dos cursos em assets/.

Uso (na raiz do projeto):
  python tools/pranchas/build.py                 # todas
  python tools/pranchas/build.py civil,geologia  # só as indicadas
  python tools/pranchas/reitoria.py assets/reitoria.svg
"""
import re, sys, importlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
from kit import Plate

themes = (REPO / "css/themes.css").read_text()
ACC = {n: re.search(r"--course-accent:\s*([^;]+);", b).group(1).strip()
       for n, b in re.findall(r'\[data-theme="([^"]+)"\]\s*\{([^}]*)\}', themes)}
only = sys.argv[1].split(",") if len(sys.argv) > 1 else None
M = {}
for letter in "abcdef":
    M.update(importlib.import_module(f"motifs_{letter}").M)
for name, (fn, title, frame) in M.items():
    if only and name not in only:
        continue
    p = Plate(ACC[name], seed=sum(map(ord, name)))
    fn(p)
    (REPO / "assets" / f"{name}.svg").write_text(p.svg(title, frame))
    print(name)
