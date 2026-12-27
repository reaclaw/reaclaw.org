#!/usr/bin/env python3
"""Put the logo and the files in examples/ into index.html.

index.html is what gets served, and it's committed, so hosting needs no build
step. Edit index.src.html or an example, then run this. `--check` only compares.
"""
import html, pathlib, sys

here = pathlib.Path(__file__).parent
PANES = [
    ("curl", "chord.sh", "", "Paste it into bash. Set <code>REACLAW_KEY</code> first."),
    ("Python", "chord.py", "", "Python 3, nothing to install."),
    ("JavaScript", "chord.mjs", "", "Node 20 or newer, nothing to install."),
    ("PowerShell", "chord.ps1", "", "PowerShell 7 on Windows or Linux."),
    ("Newman", "newman.sh", "", "The same job as a test suite with 10 checks. Import the <a href=\"examples/reaclaw.postman_collection.json\" download>collection</a> into Postman to click through it."),
    ("GitHub Actions", "github-actions.yml", "", "Boots a real REAPER on a hosted runner and tests what it renders. Keep the collection file in your repository."),
    ("Lua action", "action.py", "", "Registers a Lua script as a new REAPER action, then runs it between two stock ones."),
    ("AI prompt", "prompt.txt", "text", "For any agent that can run curl, such as Claude Code. Set <code>REACLAW_KEY</code> before you start it, and approve its requests when it asks."),
]
page = (here / "index.src.html").read_text()
claw = (here / "media/claw.svg").read_text().strip()
n = 0
while "<!--CLAW-->" in page:  # ids must stay unique across copies
    n += 1
    page = page.replace("<!--CLAW-->", claw.replace('id="', f'id="c{n}').replace("url(#", f"url(#c{n}"), 1)
page = page.replace("<!--PANES-->", "\n".join(
    f'<div class="pane" id="ex{i}" data-name="{name}" data-lang="{lang}"><p>{note}</p>'
    f'<pre tabindex="0">{html.escape((here / "examples" / f).read_text().rstrip(), quote=False)}</pre></div>'
    for i, (name, f, lang, note) in enumerate(PANES)))
out = here / "index.html"
if "--check" in sys.argv:
    sys.exit(0 if out.read_text() == page else "index.html is out of date: run build.py")
out.write_text(page)
print("wrote", out, len(page), "bytes")
