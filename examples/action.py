import json, os, ssl, urllib.request

LUA = """
-- Colour every selected track along a gradient. One undo step.
local n = reaper.CountSelectedTracks(0)
reaper.Undo_BeginBlock()
for i = 0, n - 1 do
  local x = i / math.max(1, n - 1)
  local r, g, b = 33 + 69 * x, 148 + 48 * x, 206 - 158 * x
  reaper.SetTrackColor(reaper.GetSelectedTrack(0, i),
    reaper.ColorToNative(r // 1 | 0, g // 1 | 0, b // 1 | 0))
end
reaper.Undo_EndBlock("Gradient tracks", -1)
"""

def reaper(path, body):
    req = urllib.request.Request("https://localhost:9091" + path, json.dumps(body).encode(),
                                 {"Authorization": "Bearer " + os.environ["REACLAW_KEY"]})
    return json.load(urllib.request.urlopen(req, context=ssl._create_unverified_context()))

# Register it once: it joins REAPER's action list, ready for a shortcut or toolbar.
action = reaper("/scripts/register", {"name": "gradient_tracks", "script": LUA})["action_id"]

# Then run it between two stock actions: select all tracks, gradient, unselect all.
for step in (40296, action, 40297):
    reaper("/execute/action", {"id": step})
