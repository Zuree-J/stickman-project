# Jimmy Stick S2 narrator - VoxCPM2 (openbmb/VoxCPM2), dijalankan di Google Colab (GPU T4).
# Lihat README.md. Referensi: Suara D (narasi-s1/referensi_suara_D.mp3, sama dengan S1), isi REF_TEXT dengan teks persis rekaman itu.
# Jalankan: python narasi-s2/tts_s2_voxcpm2.py [nomor episode ...]
# Hasil: /content/narasi_s2.zip (satu wav per baris). Baris yang sudah jadi dilewati kalau dijalankan ulang.

import json, os, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
import numpy as np, soundfile as sf, librosa

REF_AUDIO = os.path.join(HERE, "..", "narasi-s1", "referensi_suara_D.mp3")   # Suara D (suara milikmu)
REF_TEXT  = os.environ.get("REF_TEXT", "Four point six billion years ago, Earth was a ball of fire. And this is its story.")  # <- wajib persis
LINES     = os.path.join(HERE, "lines_s2.json")
OUT_DIR   = "/content/narasi_s2"
CFG, STEPS = 2.0, 20
PITCH_RANGE = None      # contoh (85, 180) untuk suara rendah; None = tanpa cek pitch
MAX_TRY = 3

assert os.path.exists(REF_AUDIO), f"Referensi tidak ditemukan: {REF_AUDIO}"
assert "TULIS DI SINI" not in REF_TEXT, "Isi REF_TEXT dengan teks persis rekaman referensi."

from voxcpm import VoxCPM
model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=True)
SR = model.tts_model.sample_rate

def median_pitch(y):
    f0, vflag, _ = librosa.pyin(y.astype(np.float32), fmin=60, fmax=400, sr=SR)
    f0 = f0[~np.isnan(f0)]
    return float(np.median(f0)) if len(f0) else 0.0

def trim_norm(y):
    y, _ = librosa.effects.trim(y, top_db=35)
    peak = np.max(np.abs(y)) or 1.0
    return (y / peak * 0.89).astype(np.float32)

lines = json.load(open(LINES))
only = {int(a) for a in sys.argv[1:]}
os.makedirs(OUT_DIR, exist_ok=True)
for i, L in enumerate(lines, 1):
    if only and L["episode"] not in only: continue
    path = f'{OUT_DIR}/{L["id"]}.wav'
    if os.path.exists(path): continue
    for t in range(1, MAX_TRY + 1):
        y = model.generate(text=L["text"], prompt_wav_path=REF_AUDIO, prompt_text=REF_TEXT,
                           reference_wav_path=REF_AUDIO, cfg_value=CFG, inference_timesteps=STEPS)
        y = trim_norm(np.asarray(y))
        if PITCH_RANGE is None: break
        p = median_pitch(y)
        if PITCH_RANGE[0] <= p <= PITCH_RANGE[1]: break
        print(f'  pitch {p:.0f} Hz di luar rentang, ulang ({t}/{MAX_TRY})')
    sf.write(path, y, SR)
    print(f'[{i}/{len(lines)}] {L["id"]}  {len(y)/SR:.1f}s  {L["text"]}')

with zipfile.ZipFile("/content/narasi_s2.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(OUT_DIR)):
        z.write(f"{OUT_DIR}/{f}", f)
print("Selesai: /content/narasi_s2.zip")
