# GitHub Setup Instructions

File ini berisi instruksi untuk setup repository GitHub untuk pertama kali.

## Sebelum Upload ke GitHub

### 1. Ganti Placeholder

Beberapa file mengandung placeholder `YOUR_USERNAME` yang perlu diganti dengan username GitHub Anda:

**File yang perlu diupdate:**
- `setup.py` - Ganti semua `YOUR_USERNAME` dengan username GitHub Anda
- `CHANGELOG.md` - Ganti URL release link
- `CONTRIBUTING.md` - Ganti URL clone link (2 tempat)

**Cara cepat:**
1. Buka setiap file
2. Ganti `YOUR_USERNAME` dengan username GitHub Anda
3. Atau gunakan Find & Replace di editor

### 2. Verifikasi File

Pastikan semua file berikut ada:
- ✅ `.gitignore` - Untuk exclude file yang tidak perlu
- ✅ `LICENSE` - MIT License
- ✅ `README.md` - Dokumentasi lengkap
- ✅ `CONTRIBUTING.md` - Guidelines kontribusi
- ✅ `CHANGELOG.md` - History perubahan
- ✅ `setup.py` - Package metadata
- ✅ `requirements.txt` - Dependencies
- ✅ Source code files (`main.py`, `gui.py`, `image_processor.py`)

### 3. Check Data Sensitif

Pastikan tidak ada data sensitif:
- ✅ Tidak ada API keys
- ✅ Tidak ada passwords
- ✅ Tidak ada credentials
- ✅ Tidak ada tokens
- ✅ `.gitignore` sudah mencakup file sensitif

## Upload ke GitHub

### 1. Buat Repository Baru

1. Login ke GitHub
2. Klik "New repository"
3. Nama: `pyUPscale` (atau nama lain)
4. Description: "Image upscaling application with GUI supporting up to 8K resolution"
5. Pilih Public atau Private
6. **JANGAN** initialize dengan README, .gitignore, atau license (kita sudah punya)
7. Klik "Create repository"

### 2. Initialize Git (jika belum)

```bash
git init
git add .
git commit -m "Initial commit: pyUPscale v1.0.0"
```

### 3. Add Remote dan Push

```bash
git remote add origin https://github.com/YOUR_USERNAME/pyUPscale.git
git branch -M main
git push -u origin main
```

Ganti `YOUR_USERNAME` dengan username GitHub Anda.

## Setelah Upload

### 1. Update Repository Settings

1. Buka repository settings
2. Add topics: `python`, `image-processing`, `upscaling`, `super-resolution`, `gui`, `tkinter`
3. Add description lengkap
4. Enable Issues (untuk bug reports)
5. Enable Discussions (opsional)

### 2. Tambahkan Screenshots

1. Ambil screenshot aplikasi
2. Simpan di folder `docs/` atau `screenshots/`
3. Update README.md dengan link screenshot

### 3. Buat Release

1. Buka "Releases"
2. Klik "Create a new release"
3. Tag: `v1.0.0`
4. Title: `v1.0.0 - Initial Release`
5. Description: Copy dari CHANGELOG.md
6. Publish release

### 4. Tambahkan Badges (Opsional)

Jika ingin menambahkan badges tambahan, update README.md dengan:
- GitHub Stars
- GitHub Forks
- GitHub Issues
- GitHub License

Contoh:
```markdown
![GitHub stars](https://img.shields.io/github/stars/YOUR_USERNAME/pyUPscale?style=social)
![GitHub forks](https://img.shields.io/github/forks/YOUR_USERNAME/pyUPscale?style=social)
```

## Checklist Final

- [ ] Semua placeholder `YOUR_USERNAME` sudah diganti
- [ ] Semua file penting sudah ada
- [ ] Tidak ada data sensitif
- [ ] README.md sudah lengkap
- [ ] Repository sudah diupload
- [ ] Repository settings sudah dikonfigurasi
- [ ] Release pertama sudah dibuat
- [ ] Screenshots sudah ditambahkan (opsional)

## Troubleshooting

### Error: "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/pyUPscale.git
```

### Error: "Permission denied"
- Pastikan Anda sudah login ke GitHub
- Check credentials dengan: `git config --global user.name` dan `git config --global user.email`

### File tidak muncul di GitHub
- Pastikan file tidak di-ignore oleh `.gitignore`
- Check dengan: `git status`

---

**Good luck dengan upload ke GitHub! 🚀**

