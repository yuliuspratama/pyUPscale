# Changelog

Semua perubahan penting pada proyek ini akan didokumentasikan di file ini.

Format berdasarkan [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
dan proyek ini mengikuti [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-01-XX

### Added
- ✅ Upscale gambar hingga resolusi 8K (7680x4320)
- ✅ Preview gambar sebelum dan sesudah upscale
- ✅ 6 metode upscaling tradisional:
  - Lanczos (terbaik untuk detail)
  - Bicubic (kualitas baik)
  - Bilinear (cukup cepat)
  - Hamming (untuk detail halus)
  - Nearest (paling cepat)
  - Box (untuk area besar)
- ✅ 2 metode OpenCV (memerlukan opencv-python):
  - Lanczos 4-tap (lebih halus dari Lanczos standar)
  - Area (baik untuk upscale halus)
- ✅ 3 metode Advanced (selalu tersedia):
  - Multi-pass (upscale bertahap)
  - Sharpening (dengan post-processing)
  - Multi-pass + Sharpening (kombinasi)
- ✅ 3 metode AI-based (memerlukan library khusus):
  - Real-ESRGAN (dengan onnxruntime/torch)
  - ESRGAN (dengan PyTorch)
  - Waifu2x (untuk anime/art)
- ✅ Sistem deteksi hardware otomatis
- ✅ Auto-disable metode jika hardware/library tidak tersedia
- ✅ Status indicator untuk setiap metode
- ✅ Opsi preserve aspect ratio
- ✅ Support berbagai format gambar (PNG, JPG, WEBP, BMP, TIFF)
- ✅ GUI yang mudah digunakan dengan tkinter
- ✅ Validasi input dan error handling
- ✅ Progress bar untuk proses upscaling
- ✅ Preview sebelum dan sesudah upscale

### Technical
- Modular architecture dengan separation of concerns
- Image processing module (`image_processor.py`)
- GUI module (`gui.py`)
- Main entry point (`main.py`)
- Comprehensive error handling
- Thread-safe processing untuk UI responsif

### Documentation
- README.md lengkap dengan dokumentasi semua metode
- CONTRIBUTING.md untuk guidelines kontribusi
- LICENSE (MIT License)
- CHANGELOG.md untuk version history

[1.0.0]: https://github.com/YOUR_USERNAME/pyUPscale/releases/tag/v1.0.0

