# Chatbot FAQ Regulasi Akademik Telkom University

Proyek 2 Generative AI – Fine-Tuning Local LLM · **Kelompok 11**

Chatbot lokal yang menjawab pertanyaan mahasiswa seputar peraturan akademik Telkom University.
Model **Llama 3.2 3B Instruct** di-fine-tune dengan metode **QLoRA** (Unsloth), dikonversi ke **GGUF**,
dijalankan dengan **Ollama**, dan diberi antarmuka **Gradio**.

## Anggota & Peran

| Peran | Nama | NIM | Tanggung jawab |
|---|---|---|---|
| Anggota 1 – Data Engineer & Prep Specialist | _(isi)_ | _(isi)_ | Kurasi & pemformatan dataset (`data/`) |
| Anggota 2 – ML/Fine-Tuning Engineer | _(isi)_ | _(isi)_ | Training QLoRA (`notebooks/02_finetuning_qlora.ipynb`) |
| Anggota 3 – Deployment & Integration Specialist | _(isi)_ | _(isi)_ | GGUF, Ollama, UI Gradio (`deployment/`) |
| Anggota 4 – Technical Writer & QA Engineer | _(isi)_ | _(isi)_ | Evaluasi & laporan tutorial (`evaluation/`, `docs/`) |

Anggota kelompok: Nur Aisya Jamil (103012330138), Ainun Widyah Astanti (103012300101),
Atha Imtinan Ukirhayekti Larasati (103012300183).

## Arsitektur

```
Pedoman Akademik (PDF)
        │  Anggota 1: ekstraksi → tanya-jawab → JSONL
        ▼
data/processed/dataset.jsonl
        │  Anggota 2: QLoRA fine-tuning (Unsloth, Google Colab T4)
        ▼
LoRA adapter ──► merge + kuantisasi GGUF (q4_k_m)
        │  Anggota 3
        ▼
Ollama (model: chatbot-telu) ◄── UI Gradio (deployment/app.py)
        │  Anggota 4
        ▼
Evaluasi sebelum vs sesudah fine-tuning + laporan tutorial
```

## Struktur Repositori

```
├── data/
│   ├── raw/                    # dokumen sumber (PDF pedoman akademik)
│   └── processed/
│       └── dataset_contoh.jsonl  # contoh format; dataset final: dataset.jsonl
├── notebooks/
│   └── 02_finetuning_qlora.ipynb # training QLoRA + kurva loss + ekspor GGUF
├── deployment/
│   ├── Modelfile               # konfigurasi model Ollama
│   └── app.py                  # UI Gradio
├── evaluation/
│   └── pertanyaan_uji.txt      # daftar pertanyaan untuk perbandingan sebelum/sesudah
├── docs/                       # laporan tutorial & screenshot
├── outputs/                    # log training, grafik loss, hasil evaluasi (tanpa bobot model)
└── requirements.txt
```

## Cara Menjalankan (ringkas)

1. **Dataset** – letakkan dataset final di `data/processed/dataset.jsonl` dengan format seperti `dataset_contoh.jsonl`.
2. **Fine-tuning** – buka `notebooks/02_finetuning_qlora.ipynb` di Google Colab (Runtime → GPU T4), upload `dataset.jsonl`, jalankan semua sel.
   Hasil: grafik loss, log training, perbandingan jawaban, dan file `.gguf`.
3. **Deploy lokal**
   ```bash
   # taruh file .gguf hasil training di folder deployment/
   cd deployment
   ollama create chatbot-telu -f Modelfile
   ollama run chatbot-telu
   ```
4. **UI**
   ```bash
   pip install -r requirements.txt
   python deployment/app.py
   ```

> File bobot model (`*.gguf`, `*.safetensors`) tidak di-commit karena ukurannya besar.
> Simpan di Google Drive / Hugging Face Hub dan cantumkan link-nya di sini.

## Link

- Model (GGUF): _(isi link)_
- Laporan tutorial: _(isi link)_
