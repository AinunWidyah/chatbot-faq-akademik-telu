---
language: id
license: other
task_categories: [question-answering, text-generation]
pretty_name: Telkom University Regulasi Akademik QA
size_categories: [n<1K]
---
# Dataset QA Regulasi Akademik Universitas Telkom

Dataset instruksi (Bahasa Indonesia) hasil kurasi dari tiga dokumen peraturan resmi Universitas Telkom:

| source_id | Dokumen | Jumlah |
|---|---|---|
| TAK | Peraturan Universitas Telkom No. KR.1149/KMH08/KKA-PKM/2025 tentang Pedoman Transkrip Aktivitas Kemahasiswaan (TAK) | 54 |
| CUM | Peraturan Universitas Telkom No. PU.028/AKD03/AKD-BPA/2024 tentang Kriteria Tambahan Predikat Summa Cumlaude dan Cumlaude | 10 |
| AKD | Peraturan Universitas Telkom No. PU.011/AKD01/AKD-BPA/2026 tentang Pedoman Akademik Universitas Telkom | 49 |

Total: 113 contoh (train 102 / validation 11, seed 42).

## File
- `telkom_regulasi_instruct_full.jsonl` : seluruh data format Alpaca (`instruction`, `input`, `output`) + metadata
- `train.jsonl`, `validation.jsonl` : split format Alpaca
- `telkom_regulasi_chat_train.jsonl`, `telkom_regulasi_chat_validation.jsonl` : format chat (`messages` system/user/assistant) untuk SFT dengan chat template

## Skema
`id`, `instruction`, `input` (kosong), `output`, `source_id`, `source`, `category`, `reference` (pasal/lampiran).

## Pemuatan
```python
from datasets import load_dataset
ds = load_dataset("json", data_files={"train": "train.jsonl", "validation": "validation.jsonl"})
```

## Catatan kurasi
- Dibuat manual dari teks PDF dan dikurasi per pasal; bukan terjemahan/ekstraksi otomatis penuh.
- Lampiran II dan IV Pedoman TAK tidak konsisten soal TAK pilihan D3 (5 vs 4 poin); dicatat dalam satu entri.
- Pedoman Akademik 2026 mencabut Pedoman 2024; PU.028/2024 bersifat terpisah dan perlu dicek pembaruannya.
- Dokumen sumber adalah peraturan resmi; gunakan model hasil finetuning sebagai alat bantu, bukan pengganti rujukan resmi.
Distribusi kategori: {'definisi': 8, 'fungsi': 1, 'lingkup': 1, 'pelaporan': 6, 'nilai kumulatif': 5, 'predikat': 11, 'sanksi': 2, 'pemberlakuan': 1, 'syarat minimum': 6, 'nilai kegiatan': 22, 'umum': 2, 'gelar dan predikat': 2, 'bahasa asing': 1, 'beban studi': 5, 'semester': 1, 'penilaian': 5, 'evaluasi studi': 4, 'kelulusan': 3, 'tugas akhir': 4, 'program khusus': 3, 'mobilitas': 2, 'pembelajaran': 4, 'RPL': 1, 'layanan mahasiswa': 7, 'mata kuliah': 1, 'kurikulum': 1, 'integritas akademik': 1, 'lintas dokumen': 3}
