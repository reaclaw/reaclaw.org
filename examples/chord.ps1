# PowerShell 7. $env:REACLAW_KEY: in REAPER, Extensions > ReaClaw > Copy API key
$ErrorActionPreference = "Stop"

function reaper($Method, $Path, $Body = @{}) {
  $call = @{
    Method = $Method; Uri = "https://localhost:9091$Path"; SkipCertificateCheck = $true
    Headers = @{ Authorization = "Bearer $env:REACLAW_KEY" }
  }
  if ($Method -ne "GET") { $call.Body = $Body | ConvertTo-Json -Depth 9 }
  Invoke-RestMethod @call
}

$mix = Join-Path ([IO.Path]::GetTempPath()) "chord.wav"
reaper POST /project/reset   # blanks the open project; refuses if it has unsaved work
reaper POST /state/tracks @{ create = @(@{ name = "Synth"; instrument = "ReaSynth"; volume_db = -9 }) }
reaper POST /state/items  @{ create = @(@{ track = 0; position = 0; length = 4; midi = $true }) }
reaper POST /state/items/0/midi @{
  notes = @(57, 60, 64 | ForEach-Object { @{ pitch = $_; start_time = 0; end_time = 3.5 } })
}
reaper POST /render @{ output = $mix }
(reaper GET "/analysis/file?path=$([uri]::EscapeDataString($mix))").loudness | Format-List
