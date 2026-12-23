import sys, os, json, time, mlx_whisper
MODEL = "mlx-community/whisper-large-v3-turbo"
for path in sys.argv[1:]:
    vid = os.path.splitext(os.path.basename(path))[0]
    out = f"tx/{vid}.txt"
    if os.path.exists(out):
        continue
    t = time.time()
    r = mlx_whisper.transcribe(path, path_or_hf_repo=MODEL)
    with open(out, "w") as f:
        for s in r["segments"]:
            m, sec = divmod(int(s["start"]), 60)
            f.write(f"[{m:02d}:{sec:02d}] {s['text'].strip()}\n")
    print(vid, r.get("language"), f"{time.time()-t:.0f}s", flush=True)
