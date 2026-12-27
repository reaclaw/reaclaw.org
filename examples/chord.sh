# REACLAW_KEY: in REAPER, Extensions > ReaClaw > Copy API key
rc() { curl -sk --fail-with-body -X "$1" "https://localhost:9091$2" \
         -H "Authorization: Bearer $REACLAW_KEY" -d "$3"; }

rc POST /project/reset &&   # blanks the open project; stops here if it has unsaved work
rc POST /state/tracks '{"create": [{"name": "Synth", "instrument": "ReaSynth", "volume_db": -9}]}' &&
rc POST /state/items  '{"create": [{"track": 0, "position": 0, "length": 4, "midi": true}]}' &&
rc POST /state/items/0/midi '{"notes": [
  {"pitch": 57, "start_time": 0, "end_time": 3.5},
  {"pitch": 60, "start_time": 0, "end_time": 3.5},
  {"pitch": 64, "start_time": 0, "end_time": 3.5}]}' &&
rc POST /render '{"output": "/tmp/chord.wav"}' &&
rc GET  "/analysis/file?path=/tmp/chord.wav"      # loudness, peaks, clipping
