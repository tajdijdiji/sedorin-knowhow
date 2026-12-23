import sys, os, time, glob, mlx_whisper
MODEL = "mlx-community/whisper-large-v3-turbo"
base = os.path.expanduser("./research/fba_yt")
ids = [l.strip() for l in open(f"{base}/ids.txt") if l.strip()]
for vid in ids:
    out = f"{base}/transcripts/{vid}.txt"
    if os.path.exists(out): continue
    fail = f"{base}/audio/{vid}.fail"
    def find():
        for e in ("m4a", "webm", "opus", "mp4"):
            p = f"{base}/audio/{vid}.{e}"
            if os.path.exists(p): return p
    a = find()
    while a is None and not os.path.exists(fail):
        time.sleep(10); a = find()
    if a is None:
        print("SKIP", vid, flush=True); continue
    time.sleep(3)
    t = time.time()
    try:
        r = mlx_whisper.transcribe(a, path_or_hf_repo=MODEL)
    except Exception as e:
        print("TXFAIL", vid, e, flush=True); continue
    with open(out + ".tmp", "w") as f:
        for s in r["segments"]:
            m, sec = divmod(int(s["start"]), 60)
            f.write(f"[{m:02d}:{sec:02d}] {s['text'].strip()}\n")
    os.rename(out + ".tmp", out)
    os.remove(a)
    print(vid, r.get("language"), f"{time.time()-t:.0f}s", flush=True)
print("ALLDONE", flush=True)
