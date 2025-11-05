# 🖼️ pyUPscale - Image Upscale 8K Application

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)
![Status](https://img.shields.io/badge/status-stable-brightgreen.svg)

**Aplikasi Python dengan GUI untuk upscale gambar hingga resolusi 8K menggunakan metode tradisional dan AI-based.**

[Features](#-fitur) • [Installation](#-instalasi) • [Usage](#-cara-penggunaan) • [Contributing](./CONTRIBUTING.md) • [License](./LICENSE)

</div>

---

## 📋 Table of Contents

- [Fitur](#-fitur)
- [Screenshots](#-screenshots)
- [Instalasi](#-instalasi)
- [Cara Penggunaan](#-cara-penggunaan)
- [Metode Upscaling](#-metode-upscaling)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)
- [Acknowledgments](#-acknowledgments)

## 🚀 Fitur

- ✅ Upscale gambar hingga resolusi 8K (7680x4320)
- ✅ Preview gambar sebelum dan sesudah upscale
- ✅ Multiple metode upscaling tradisional (6 metode: Lanczos, Bicubic, Bilinear, Hamming, Nearest, Box)
- ✅ Metode OpenCV (2 metode: Lanczos 4-tap, Area) dengan auto-disable jika library tidak tersedia
- ✅ Metode Advanced (3 metode: Multi-pass, Sharpening, Multi-pass + Sharpening) - selalu tersedia
- ✅ Metode AI-based (3 metode: Real-ESRGAN, ESRGAN, Waifu2x) dengan auto-disable jika hardware tidak support
- ✅ Sistem deteksi hardware otomatis dengan status indicator untuk setiap metode
- ✅ Opsi preserve aspect ratio
- ✅ Support berbagai format gambar (PNG, JPG, WEBP, BMP, TIFF)
- ✅ GUI yang mudah digunakan dengan tkinter
- ✅ Validasi input dan error handling

## 📸 Screenshots

> **Note:** Screenshots akan ditambahkan setelah aplikasi diupload ke GitHub.

### GUI Interface
- Preview gambar sebelum dan sesudah upscale
- Status indicator untuk setiap metode
- Progress bar untuk monitoring proses

### Metode Upscaling
- Traditional methods (6 metode)
- OpenCV methods (2 metode)
- Advanced methods (3 metode)
- AI-based methods (3 metode)

## 📦 Instalasi

### 1. Pastikan Python terinstall

Aplikasi ini membutuhkan Python 3.7 atau lebih baru.

### 2. Install dependencies

**Dependencies Dasar (Wajib):**
```bash
pip install Pillow>=10.0.0
```

**Dependencies Opsional (untuk metode tambahan):**

Untuk OpenCV methods (Lanczos 4-tap, Area):
```bash
pip install opencv-python>=4.5.0
```

Untuk AI methods (Real-ESRGAN, ESRGAN):
```bash
# Untuk CPU
pip install onnxruntime>=1.15.0

# Atau untuk GPU (memerlukan CUDA)
pip install onnxruntime-gpu>=1.15.0

# Atau menggunakan PyTorch untuk ESRGAN
pip install torch>=2.0.0
```

Untuk Waifu2x (anime/art upscaling):
```bash
pip install waifu2x-ncnn-py>=1.0.0
```

**Catatan:** Metode yang memerlukan library tambahan akan otomatis **disable** jika library tidak tersedia, dengan keterangan "Sistem tidak mumpuni".

## Cara Penggunaan

### Menjalankan Aplikasi

```bash
python main.py
```

Atau langsung dari module GUI:

```bash
python gui.py
```

### Langkah-langkah

1. **Pilih Gambar**: Klik tombol "Pilih Gambar" untuk memilih file gambar yang ingin di-upscale
2. **Set Resolusi Target**: Masukkan lebar dan tinggi target (maksimal 7680x4320 untuk 8K)
3. **Pilih Metode**: Pilih metode upscaling yang diinginkan:
   - **Metode Tradisional** (selalu tersedia):
     - **Lanczos**: Kualitas terbaik, sedikit lebih lambat
     - **Bicubic**: Kualitas baik, kecepatan sedang
     - **Bilinear**: Lebih cepat, kualitas cukup
     - **Hamming**: Kualitas baik, untuk detail halus
     - **Nearest**: Paling cepat, kualitas rendah (pixelated)
     - **Box**: Cepat, cocok untuk downscale
   - **Metode OpenCV** (perlu opencv-python):
     - **Lanczos 4-tap**: Lanczos dengan 4-tap, lebih halus
     - **Area**: Baik untuk upscale halus
   - **Metode Advanced** (selalu tersedia):
     - **Multi-pass**: Upscale bertahap untuk kualitas lebih baik
     - **Sharpening**: Upscale dengan sharpening post-processing
     - **Multi-pass + Sharpening**: Kombinasi keduanya
   - **Metode AI** (perlu library khusus):
     - **Real-ESRGAN**: Kualitas terbaik dengan AI
     - **ESRGAN**: Enhanced Super-Resolution GAN
     - **Waifu2x**: Khusus untuk anime/art
4. **Pertahankan Aspect Ratio**: Centang opsi ini jika ingin mempertahankan rasio aspek gambar
5. **Upscale**: Klik tombol "Upscale Gambar" untuk memproses
6. **Simpan**: Setelah selesai, klik "Simpan Gambar" untuk menyimpan hasil

## Format yang Didukung

### Input
- PNG
- JPEG/JPG
- WEBP
- BMP
- TIFF/TIF

### Output
- PNG (lossless)
- JPEG/JPG (dengan quality setting)
- WEBP
- BMP
- TIFF

## Batasan

- Resolusi maksimal: **7680 x 4320** (8K UHD)
- Proses upscaling untuk gambar besar mungkin memakan waktu lebih lama
- Memory usage bergantung pada ukuran gambar input dan output

## Struktur Proyek

```
pyUPscale/
├── main.py                 # Entry point aplikasi
├── gui.py                  # GUI module dengan tkinter
├── image_processor.py      # Image processing module
├── requirements.txt        # Dependencies
└── README.md              # Dokumentasi
```

## Metode Upscaling

### Metode Tradisional

#### Lanczos
- **Kualitas**: Terbaik untuk detail dan sharpness
- **Kecepatan**: Sedang
- **Rekomendasi**: Untuk foto dan gambar dengan detail halus

#### Bicubic
- **Kualitas**: Baik, smooth interpolation
- **Kecepatan**: Cukup cepat
- **Rekomendasi**: Untuk kebanyakan kasus penggunaan

#### Bilinear
- **Kualitas**: Cukup, sedikit blur pada detail
- **Kecepatan**: Cukup cepat
- **Rekomendasi**: Untuk preview cepat atau gambar sederhana

#### Hamming
- **Kualitas**: Baik, untuk detail halus
- **Kecepatan**: Sedang
- **Rekomendasi**: Untuk gambar dengan tekstur halus

#### Nearest
- **Kualitas**: Rendah, pixelated
- **Kecepatan**: Paling cepat
- **Rekomendasi**: Untuk preview sangat cepat atau pixel art

#### Box
- **Kualitas**: Cukup, untuk area besar
- **Kecepatan**: Cukup cepat
- **Rekomendasi**: Untuk downscale atau area sederhana

### Metode OpenCV (Perlu opencv-python)

#### Lanczos 4-tap
- **Kualitas**: Sangat baik, lebih halus dari Lanczos 3-tap
- **Kecepatan**: Sedang-lambat
- **Persyaratan**: Memerlukan `opencv-python`
- **Rekomendasi**: Untuk hasil yang lebih halus dari Lanczos standar
- **Catatan**: Akan disable dengan pesan "Sistem tidak mumpuni (OpenCV tidak tersedia)" jika library tidak terinstall

#### Area
- **Kualitas**: Baik untuk upscale halus
- **Kecepatan**: Cukup cepat
- **Persyaratan**: Memerlukan `opencv-python`
- **Rekomendasi**: Untuk upscale halus dengan detail yang terjaga

### Metode Advanced (Selalu Tersedia)

#### Multi-pass
- **Kualitas**: Sangat baik, upscale bertahap
- **Kecepatan**: Sedang-lambat (karena multiple passes)
- **Cara kerja**: Upscale bertahap (2x, lalu 2x lagi, dst) untuk kualitas lebih baik
- **Rekomendasi**: Untuk hasil kualitas tinggi tanpa library tambahan

#### Sharpening
- **Kualitas**: Baik dengan detail yang lebih tajam
- **Kecepatan**: Sedang
- **Cara kerja**: Upscale dengan Lanczos lalu apply sharpening filter
- **Rekomendasi**: Untuk gambar yang perlu detail lebih tajam

#### Multi-pass + Sharpening
- **Kualitas**: Terbaik dari metode advanced
- **Kecepatan**: Lambat (kombinasi multi-pass dan sharpening)
- **Cara kerja**: Kombinasi multi-pass upscaling + sharpening
- **Rekomendasi**: Untuk hasil kualitas maksimal tanpa library AI

### Metode AI (Opsional - Perlu Library Khusus)

#### Real-ESRGAN
- **Kualitas**: Terbaik dengan AI enhancement
- **Kecepatan**: Lambat (tergantung hardware)
- **Persyaratan**: Memerlukan onnxruntime atau torch
- **Rekomendasi**: Untuk hasil kualitas maksimal dengan AI
- **Catatan**: Akan disable dengan pesan "Sistem tidak mumpuni" jika library tidak tersedia

#### ESRGAN
- **Kualitas**: Sangat baik dengan GAN-based enhancement
- **Kecepatan**: Lambat (tergantung hardware)
- **Persyaratan**: Memerlukan PyTorch
- **Rekomendasi**: Untuk hasil kualitas tinggi dengan AI
- **Catatan**: Akan disable dengan pesan "Sistem tidak mumpuni (PyTorch tidak tersedia)" jika library tidak terinstall

#### Waifu2x
- **Kualitas**: Sangat baik untuk anime/art
- **Kecepatan**: Lambat
- **Persyaratan**: Memerlukan waifu2x library
- **Rekomendasi**: Khusus untuk gambar anime, manga, atau artwork
- **Catatan**: Akan disable dengan pesan "Sistem tidak mumpuni (Waifu2x library tidak tersedia)" jika library tidak terinstall

## Troubleshooting

### Error: "Format file tidak didukung"
- Pastikan file gambar dalam format yang didukung
- Cek ekstensi file

### Error: "Width/Height exceeds maximum"
- Resolusi target melebihi batas 8K (7680x4320)
- Kurangi resolusi target

### Aplikasi lambat saat memproses
- Normal untuk gambar berukuran besar
- Proses berjalan di background thread, UI tetap responsif
- Metode AI dan multi-pass memakan waktu lebih lama
- Pertimbangkan menggunakan metode Bilinear atau Nearest untuk proses lebih cepat

### Metode tertentu tidak tersedia (disabled)
- Metode yang disabled menunjukkan "Sistem tidak mumpuni" di GUI
- Install library yang diperlukan untuk mengaktifkan metode tersebut:
  - OpenCV methods: `pip install opencv-python`
  - AI methods: `pip install onnxruntime` atau `pip install torch`
  - Waifu2x: `pip install waifu2x-ncnn-py`
- Setelah install, restart aplikasi untuk deteksi ulang

### Memory error
- Gambar terlalu besar untuk RAM yang tersedia
- Coba kurangi resolusi target atau gunakan gambar yang lebih kecil

## 📝 Catatan Teknis

- Aplikasi menggunakan PIL/Pillow untuk image processing
- GUI dibuat dengan tkinter (built-in Python)
- Proses upscaling berjalan di background thread untuk menjaga UI responsif
- Format JPEG akan otomatis convert RGBA ke RGB jika diperlukan
- Modular architecture dengan separation of concerns

## 🤝 Contributing

Kontribusi sangat diterima! Silakan lihat [CONTRIBUTING.md](./CONTRIBUTING.md) untuk guidelines.

### Cara Berkontribusi

1. **Fork repository**
2. **Buat branch baru** (`git checkout -b feature/AmazingFeature`)
3. **Commit perubahan** (`git commit -m 'feat: Add some AmazingFeature'`)
4. **Push ke branch** (`git push origin feature/AmazingFeature`)
5. **Buka Pull Request**

Silakan baca [CONTRIBUTING.md](./CONTRIBUTING.md) untuk detail lebih lanjut tentang:
- Code style guidelines
- Testing requirements
- Pull request process
- Issue reporting

## 📄 License

Proyek ini menggunakan [MIT License](./LICENSE).

Distribusi bebas, modifikasi, dan penggunaan untuk tujuan komersial maupun non-komersial.

## 🙏 Acknowledgments

### Libraries & Tools

- **[Pillow (PIL)](https://pillow.readthedocs.io/)** - Image processing library
- **[OpenCV](https://opencv.org/)** - Computer vision library (optional)
- **[ONNX Runtime](https://onnxruntime.ai/)** - AI inference (optional)
- **[PyTorch](https://pytorch.org/)** - Deep learning framework (optional)
- **[Waifu2x](https://github.com/nihui/waifu2x-ncnn-vulkan-python)** - Anime upscaling (optional)

### Inspiration

- Real-ESRGAN untuk metode AI upscaling
- Berbagai algoritma upscaling tradisional
- Komunitas open-source untuk feedback dan saran

### Contributors

Terima kasih kepada semua yang telah berkontribusi pada proyek ini!

---

<div align="center">

**⭐ Jika proyek ini membantu Anda, pertimbangkan untuk memberikan star! ⭐**

[⬆ Kembali ke atas](#-pyupscale---image-upscale-8k-application)

Made with ❤️ by the pyUPscale community

</div>

