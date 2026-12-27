import json, os, ssl, tempfile, urllib.parse, urllib.request

KEY = os.environ["REACLAW_KEY"]
TLS = ssl._create_unverified_context()   # self-signed certificate on localhost

def reaper(method, path, body=None):
    req = urllib.request.Request(
        "https://localhost:9091" + path, method=method,
        data=json.dumps(body or {}).encode(),
        headers={"Authorization": f"Bearer {KEY}"})
    with urllib.request.urlopen(req, context=TLS) as r:
        return json.load(r)

reaper("POST", "/project/reset")   # blanks the open project; refuses if it has unsaved work
reaper("POST", "/state/tracks", {"create": [{"name": "Synth", "instrument": "ReaSynth", "volume_db": -9}]})
reaper("POST", "/state/items", {"create": [{"track": 0, "position": 0, "length": 4, "midi": True}]})
reaper("POST", "/state/items/0/midi", {"notes": [
    {"pitch": p, "start_time": 0, "end_time": 3.5} for p in (57, 60, 64)]})

mix = os.path.join(tempfile.gettempdir(), "chord.wav")
reaper("POST", "/render", {"output": mix})
print(reaper("GET", "/analysis/file?path=" + urllib.parse.quote(mix))["loudness"])
