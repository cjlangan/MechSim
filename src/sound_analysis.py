# python3 src/sound_analysis.py audio/{nk-cream,cherrymx-red-pbt,creamy-generic,leobog-reaper}

import json, re, subprocess, sys
from pathlib import Path

print("| pack | bright Hz | length | peak |")

for pack in map(Path, sys.argv[1:]):
    cfg = json.loads((pack / "config.json").read_text())

    v2 = "definitions" in cfg
    defs = cfg["definitions"] if v2 else cfg["defines"]
    presses = {k: v for k, v in defs.items() if v and not k.endswith(("-up", "_up"))}
    key = presses.get("KeyA") or presses.get("30")
    if not key and not v2 and cfg.get("key_define_type") == "multi" and cfg.get("sound"):
        # A has no entry of its own, so it plays the generic sound
        key = re.sub(r"\{(\d+)-\d+\}|%d", lambda m: m[1] or "0", cfg["sound"])
    key = key or next(iter(presses.values()))

    trim = []
    if "definitions" in cfg:                      # V2: [start, end] in ms
        file = key.get("audio_file") or cfg["audio_file"]
        start, end = key["timing"][0]
        trim = ["trim", f"{start/1000:.6f}", f"={end/1000:.6f}"]
    elif cfg.get("key_define_type") == "multi":   # one file per key
        file = key
    else:                                         # V1 single: [start, length]
        file = cfg["sound"]
        start, length = key
        trim = ["trim", f"{start/1000:.6f}", f"{length/1000:.6f}"]
    out = subprocess.run(["sox", pack / file, "-n", *trim, "stat"],
                         capture_output=True, text=True, check=True).stderr
    stat = {" ".join(k.split()): v.strip() for k, v in
            (l.split(":", 1) for l in out.splitlines() if ":" in l)}
    print(f"| {pack.name} | {round(float(stat['Rough frequency']), -1):.0f} "
          f"| {float(stat['Length (seconds)']) * 1000:.0f} ms "
          f"| {float(stat['Maximum amplitude']):.2f} |")
