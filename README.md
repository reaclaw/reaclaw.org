# reaclaw.org

The website for [ReaClaw](https://github.com/reaclaw/reaclaw), a REST API inside REAPER.

`index.html` is generated and committed, so hosting needs no build step. To change the page:

1. Edit `index.src.html` or a file in `examples/`.
2. Run `python3 build.py`.
3. Commit both the source and `index.html`.

To preview it, run `python3 -m http.server` here and open <http://localhost:8000>.

Report problems with ReaClaw itself in the [main repository](https://github.com/reaclaw/reaclaw/issues).
