# Contributing to pyUPscale

Terima kasih atas minat Anda untuk berkontribusi pada pyUPscale! 🎉

## Cara Berkontribusi

### Melaporkan Bug

Jika Anda menemukan bug, silakan buat issue dengan:
- Deskripsi bug yang jelas
- Langkah-langkah untuk mereproduksi bug
- Perilaku yang diharapkan vs perilaku aktual
- Screenshot (jika relevan)
- Informasi sistem (OS, Python version, dll)

### Menyarankan Fitur

Kami menyambut saran fitur! Silakan buat issue dengan:
- Deskripsi fitur yang jelas
- Alasan mengapa fitur ini berguna
- Contoh penggunaan (jika ada)

### Submit Pull Request

1. **Fork repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/pyUPscale.git
   cd pyUPscale
   ```

2. **Buat branch baru**
   ```bash
   git checkout -b feature/your-feature-name
   # atau
   git checkout -b fix/your-bug-fix
   ```

3. **Lakukan perubahan**
   - Pastikan kode mengikuti style guide (lihat bagian Code Style)
   - Tambahkan komentar jika diperlukan
   - Test perubahan Anda

4. **Commit perubahan**
   ```bash
   git add .
   git commit -m "feat: add new feature" # atau "fix: fix bug"
   ```
   
   Gunakan conventional commits:
   - `feat:` untuk fitur baru
   - `fix:` untuk perbaikan bug
   - `docs:` untuk dokumentasi
   - `style:` untuk formatting
   - `refactor:` untuk refactoring
   - `test:` untuk test
   - `chore:` untuk maintenance

5. **Push ke fork**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Buat Pull Request**
   - Buka GitHub repository Anda
   - Klik "New Pull Request"
   - Isi deskripsi perubahan
   - Link ke issue terkait (jika ada)

## Code Style

### Python Style Guide

- Ikuti PEP 8 untuk Python code style
- Gunakan 4 spaces untuk indentation (bukan tabs)
- Maximum line length: 100 characters
- Gunakan docstrings untuk semua fungsi dan class
- Type hints (opsional tapi direkomendasikan)

### Naming Conventions

- Functions: `snake_case`
- Classes: `PascalCase`
- Constants: `UPPER_SNAKE_CASE`
- Variables: `snake_case`

### Contoh Code

```python
def upscale_image(image_path: str, target_width: int, target_height: int) -> Image:
    """
    Upscale image to target resolution.
    
    Args:
        image_path: Path to input image
        target_width: Target width in pixels
        target_height: Target height in pixels
        
    Returns:
        PIL Image object
        
    Raises:
        ValueError: If image format is not supported
    """
    # Implementation
    pass
```

## Testing

Sebelum submit PR, pastikan:
- Kode berjalan tanpa error
- Tidak ada linter errors
- Fitur baru bekerja sesuai yang diharapkan
- Tidak merusak fitur yang sudah ada

## Development Setup

1. Clone repository
   ```bash
   git clone https://github.com/YOUR_USERNAME/pyUPscale.git
   cd pyUPscale
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Install development dependencies (optional)
   ```bash
   pip install black flake8 mypy pytest
   ```

4. Run aplikasi
   ```bash
   python main.py
   ```

## Pull Request Guidelines

- PR harus fokus pada satu fitur atau bug fix
- Pastikan semua test passing
- Update dokumentasi jika diperlukan
- Tambahkan entry ke CHANGELOG.md untuk perubahan yang signifikan
- PR akan di-review oleh maintainer sebelum merge

## Questions?

Jika Anda memiliki pertanyaan, silakan:
- Buat issue dengan label "question"
- Hubungi maintainer melalui GitHub Discussions

Terima kasih atas kontribusi Anda! 🙏

