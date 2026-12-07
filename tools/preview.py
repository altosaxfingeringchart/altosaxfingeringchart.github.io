"""Approximate single-file preview of the homepage WITHOUT Hugo. Usage: python3 tools/preview.py out.html
Not a Hugo build: it re-creates layouts/index.html in Python, using the same CSS, JS, SVG and data."""
import json, re, sys, base64, pathlib, html
root = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((root/"data/fingerings.json").read_text())
t = (root/"layouts/index.html").read_text()
t = t.split('{{ define "main" }}')[1].rsplit("{{ end }}",1)[0]
t = t.replace("{{ $d := hugo.Data.fingerings }}","")
sax = (root/"layouts/partials/sax.html").read_text()
t = re.sub(r'\{\{ partial "sax.html".*?\}\}', lambda m: sax, t)
btns = ""
for r in ["Low","Middle","Upper","Palm keys"]:
    btns += f'<p class="muted" style="margin:8px 0 4px">{r}</p><div class="notes">' + "".join(
      f'<button type="button" data-id="{n["id"]}" aria-pressed="false">{n["name"]}</button>' for n in D["notes"] if n["register"]==r) + "</div>"
a = t.index('{{ range slice "Low"'); b = t.index("</div>\n</section>", a); t = t[:a] + btns + "\n" + t[b:]
pdf = "data:application/pdf;base64," + base64.b64encode((root/"static/downloads/alto-sax-fingering-chart.pdf").read_bytes()).decode()
t = t.replace('{{ "downloads/alto-sax-fingering-chart.pdf" | relURL }}" download', pdf + '" download="alto-sax-fingering-chart.pdf"')
opts = "".join(f'<option value="{i}">{n["full"]}</option>' for i,n in enumerate(D["notes"]))
t = re.sub(r'\{\{ range \$i, \$n := \$d.notes \}\}<option.*?\{\{ end \}\}', lambda m: opts, t)
rows = "".join(f'<tr><th scope="row">{n["full"]}</th><td>{n["concert"]}</td><td>' + "".join(
  (f'<br><span class="muted">Alternate, {v["label"]}: </span>' if i else "") + v["text"] for i,v in enumerate(n["variants"])) + "</td></tr>" for n in D["notes"])
a = t.index("{{ range $d.notes }}<tr>"); b = t.index("</tbody>"); t = t[:a] + rows + t[b:]
md = (root/"content/_index.md").read_text().split("---",2)[2]
body = "".join(f"<h3>{x[4:]}</h3>" if x.startswith("### ") else f"<h2>{x[3:]}</h2>" if x.startswith("## ") else f"<p>{x}</p>" for x in md.strip().split("\n\n"))
t = t.replace("{{ .Content }}", body)
cards = ""
for f in sorted((root/"content").glob("*/_index.md"), key=lambda f: int(re.search(r"weight: (\d+)", f.read_text())[1])):
    s = f.read_text(); g = lambda k: re.search(k+r': "(.*)"', s)[1]
    cards += f'<li class="card"><strong>{g("title")}</strong><br><span class="muted">{g("description")}</span></li>'
a = t.index("<h2>Keep learning</h2>"); b = t.index("</section>", a)
t = t[:a] + f'<h2>Keep learning</h2><ul class="grid">{cards}</ul>' + t[b:]
a = t.index('<script type="application/json"')
t = t[:a] + f'<script type="application/json" id="data">{json.dumps(D, ensure_ascii=False)}</script><script>{(root/"assets/js/app.js").read_text()}</script>'
assert "{{" not in t, t[t.index("{{")-100:][:300]
css = (root/"assets/css/main.css").read_text()
page = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Preview: Alto Sax Fingering Chart</title><style>{css}</style></head><body><header class="site"><div class="wrap"><span class="logo">🎷 Alto Sax Fingering Guide</span><span class="muted">Preview</span></div></header><main class="wrap">{t}</main></body></html>'
pathlib.Path(sys.argv[1]).write_text(page)
