from pathlib import Path
import json
d=Path(__file__).resolve().parent
s=(d/'view.html').read_text().replace('/*PLAN*/',(d/'plan.js').read_text())
s=s.replace('/*SRC*/',(d.parent/'references/sources.json').read_text()).replace('/*GUIDE*/',json.dumps((d.parent/'references/so-tay.md').read_text(),ensure_ascii=False))
(d.parent/'Ho-so.html').write_text(s)
