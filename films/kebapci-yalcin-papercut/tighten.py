# Shortens the long sentence pauses edge-tts inserts, and shifts the word timings to match.
import json, os, wave, numpy as np
here = os.path.dirname(os.path.abspath(__file__))
MAXGAP, FADE = 0.34, 0.012
d = json.load(open(os.path.join(here, "out/captions.json"), encoding="utf-8"))
w = wave.open(os.path.join(here, "out/voice.wav")); sr, ch = w.getframerate(), w.getnchannels()
a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, ch).astype(np.float32); w.close()
words, out, cursor, shift = d["words"], [], 0, 0.0
f = int(FADE * sr); ramp = np.linspace(0, 1, f)[:, None]
for i in range(len(words) - 1):
    gap = words[i + 1]["start"] - words[i]["end"]
    words[i]["start"] = round(words[i]["start"] - shift, 3); words[i]["end"] = round(words[i]["end"] - shift, 3)
    if gap > MAXGAP:
        cut = gap - MAXGAP
        mid = (words[i]["end"] + shift + words[i + 1]["start"]) / 2
        s0, s1 = int((mid - cut / 2) * sr), int((mid + cut / 2) * sr)
        seg = a[cursor:s0].copy(); seg[-f:] *= ramp[::-1]; out.append(seg)
        a[s1:s1 + f] *= ramp; cursor = s1; shift += cut
words[-1]["start"] = round(words[-1]["start"] - shift, 3); words[-1]["end"] = round(words[-1]["end"] - shift, 3)
out.append(a[cursor:])
res = np.concatenate(out).astype(np.int16)
o = wave.open(os.path.join(here, "out/voice.wav"), "wb"); o.setnchannels(ch); o.setsampwidth(2); o.setframerate(sr); o.writeframes(res.tobytes()); o.close()
d["duration"] = round(len(res) / sr, 3); d["tightened"] = round(shift, 3)
json.dump(d, open(os.path.join(here, "out/captions.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("removed", round(shift, 2), "s; speech ends", words[-1]["end"], "; duration", d["duration"])
