// Set REACLAW_KEY, and NODE_TLS_REJECT_UNAUTHORIZED=0 for the self-signed certificate.
import { tmpdir } from "node:os";
import { join } from "node:path";

const reaper = async (method, path, body) => {
  const res = await fetch("https://localhost:9091" + path, {
    method,
    headers: { Authorization: `Bearer ${process.env.REACLAW_KEY}` },
    body: method === "GET" ? undefined : JSON.stringify(body ?? {}),
  });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
};

await reaper("POST", "/project/reset"); // blanks the open project; refuses if it has unsaved work
await reaper("POST", "/state/tracks", { create: [{ name: "Synth", instrument: "ReaSynth", volume_db: -9 }] });
await reaper("POST", "/state/items", { create: [{ track: 0, position: 0, length: 4, midi: true }] });
await reaper("POST", "/state/items/0/midi", {
  notes: [57, 60, 64].map((pitch) => ({ pitch, start_time: 0, end_time: 3.5 })),
});
const mix = join(tmpdir(), "chord.wav");
await reaper("POST", "/render", { output: mix });
console.log((await reaper("GET", `/analysis/file?path=${encodeURIComponent(mix)}`)).loudness);
