# stickman-project

Bahan produksi seri stickman **Jimmy Stick**.

## narasi-s1 · suara narator Season 1 (VoxCPM2 di Colab)

| File | Isi |
|---|---|
| `narasi-s1/tts_s1_colab.ipynb` | Notebook Colab, tinggal jalankan dari atas |
| `narasi-s1/tts_s1_voxcpm2.py` | Script generate (cfg 2.0, 20 timesteps, ultimate cloning) |
| `narasi-s1/lines_s1.json` | 211 baris narasi S1E1–S1E20, persis teks di layar, plus detik munculnya di MP4 |
| `narasi-s1/referensi_suara_D.mp3` | Rekaman referensi Suara D |

Langkah:
1. Buka notebook di Colab: https://colab.research.google.com/github/Zuree-J/stickman-project/blob/main/narasi-s1/tts_s1_colab.ipynb
2. Runtime > Change runtime type > T4 GPU.
3. `REF_TEXT` sudah terisi teks rekaman Suara D (ganti kalau referensinya diganti).
4. Jalankan semua sel. Hasilnya `narasi_s1.zip` (satu wav per baris, nama `s1eNN_KK.wav`).
5. Upload zip itu ke thread Claude untuk dipasang ke MP4 tiap episode.

## narasi-s2 · suara narator Season 2 (VoxCPM2 di Colab)

Sama persis dengan S1 (cfg 2.0, 20 timesteps, ultimate cloning, referensi Suara D dari `narasi-s1/`).

| File | Isi |
|---|---|
| `narasi-s2/tts_s2_colab.ipynb` | Notebook Colab, tinggal jalankan dari atas |
| `narasi-s2/tts_s2_voxcpm2.py` | Script generate |
| `narasi-s2/lines_s2.json` | 222 baris narasi S2E1–S2E20, persis teks di layar, plus detik muncul (`time`) dan hilang (`end`) di MP4 |

Langkah:
1. Buka notebook di Colab: https://colab.research.google.com/github/Zuree-J/stickman-project/blob/main/narasi-s2/tts_s2_colab.ipynb
2. Runtime > Change runtime type > T4 GPU.
3. Jalankan semua sel. Hasilnya `narasi_s2.zip` (satu wav per baris, nama `s2eNN_KK.wav`).
4. Upload zip itu ke thread Claude untuk dipasang ke MP4 tiap episode.
