# 📁 Organisasi File: Public vs Private

## Pemisahan File untuk GitHub (Mahasiswa) dan Lokal (Dosen)

---

## ✅ FILE YANG DI-PUSH KE GITHUB (Untuk Mahasiswa)

### Core Application Files
```
✅ backend/
   ✅ models/
      ✅ ncf.py
      ✅ vae_cf.py
      ✅ wide_deep.py
      ✅ music_ncf.py
      ✅ music_vae.py
   ✅ data/
      ✅ dataset_loader.py
      ✅ music_dataset.py
   ✅ training/
      ✅ trainer.py
   ✅ main.py
   ✅ requirements.txt

✅ frontend/
   ✅ index.html
   ✅ src/ (jika ada)

✅ notebooks/
   ✅ 01_neural_network_basics.ipynb
   ✅ 02_neural_collaborative_filtering.ipynb
   ✅ 03_vae_collaborative_filtering.ipynb
   ✅ 04_music_recommendation_case_study.ipynb

✅ aws/
   ✅ sagemaker_deployment.py

✅ Root Files
   ✅ README.md (Versi untuk mahasiswa - hands-on)
   ✅ .gitignore
   ✅ run_backend.py
   ✅ run_frontend.py
   ✅ START_ALL.bat
   ✅ docker-compose.yml (jika ada)
   ✅ CLONE_AND_RUN.md (Panduan untuk mahasiswa)
   ✅ MUSIC_RECOMMENDATION_GUIDE.md (Technical guide)
```

**Total: ~25-30 files** (Fokus hands-on, code, dan notebooks)

---

## ❌ FILE YANG TIDAK DI-PUSH (Pribadi Dosen)

### Teaching Materials (Pribadi)
```
❌ TEACHING_GUIDE.md              # Panduan mengajar step-by-step
❌ MATERI_PEMBELAJARAN.md         # Materi 150 menit detail
❌ SETUP_FROM_SCRATCH.md          # Setup detail (sudah ada di README)
❌ GITHUB_SETUP.md                # GitHub setup (internal)
❌ PUSH_TO_GITHUB_NOW.md          # Push guide (internal)
❌ GIT_COMMANDS.txt               # Git commands (internal)
```

### Documentation (Internal)
```
❌ RINGKASAN_SISTEM.md            # Summary lengkap sistem
❌ STATUS.md                      # Status development
❌ CARA_MENGGUNAKAN.md            # Cara pakai detail
❌ PANDUAN_CEPAT.md               # Quick guide
❌ MULAI_DISINI.txt               # Visual guide
❌ ARCHITECTURE.md                # Architecture detail
❌ SETUP_GUIDE.md                 # Setup guide detail
❌ QUICK_START.md                 # Quick start detail
```

### Test & Development Files
```
❌ test_api.bat                   # Test script
❌ .vscode/                       # IDE settings
❌ __pycache__/                   # Python cache
❌ *.pyc                          # Compiled Python
```

### Notes & Planning
```
❌ NOTES.md                       # Personal notes
❌ TODO.md                        # Todo list
❌ PRIVATE/                       # Private folder
```

**Total: ~15-20 files** (Tidak perlu untuk mahasiswa)

---

## 📋 Konfigurasi .gitignore

File `.gitignore` sudah dikonfigurasi untuk:

```gitignore
# FILE PRIBADI DOSEN (TIDAK DI-PUSH KE GITHUB)
TEACHING_GUIDE.md
MATERI_PEMBELAJARAN.md
RINGKASAN_SISTEM.md
STATUS.md
CARA_MENGGUNAKAN.md
PANDUAN_CEPAT.md
MULAI_DISINI.txt
SETUP_FROM_SCRATCH.md
GITHUB_SETUP.md
PUSH_TO_GITHUB_NOW.md
GIT_COMMANDS.txt
ARCHITECTURE.md
test_api.bat
NOTES.md
TODO.md
PRIVATE/
```

---

## 🎯 Strategi Pemisahan

### Untuk Mahasiswa (GitHub - Public)
**Fokus**: Hands-on, praktik, code

**Konten**:
- ✅ Code yang bisa langsung dijalankan
- ✅ Jupyter notebooks untuk belajar
- ✅ README yang jelas dan praktis
- ✅ API documentation
- ✅ Setup instructions yang simple

**Tujuan**:
- Mahasiswa bisa clone dan langsung run
- Fokus pada implementasi dan eksperimen
- Self-learning dengan notebooks
- Minimal documentation, maksimal code

### Untuk Dosen (Lokal - Private)
**Fokus**: Teaching materials, planning, internal docs

**Konten**:
- ❌ Panduan mengajar detail
- ❌ Materi pembelajaran terstruktur
- ❌ Strategi pengajaran
- ❌ Assessment rubrics
- ❌ Internal notes

**Tujuan**:
- Persiapan mengajar
- Planning dan organization
- Private notes dan improvements
- Tidak perlu di-share ke mahasiswa

---

## 🚀 Workflow Push ke GitHub

### Step 1: Verifikasi .gitignore
```bash
# Cek file yang akan di-push
git status

# Pastikan file pribadi tidak muncul
# Jika muncul, tambahkan ke .gitignore
```

### Step 2: Add & Commit
```bash
# Add hanya file yang diperlukan
git add .

# Commit
git commit -m "Initial commit: Deep Learning Recommendation System for Students"
```

### Step 3: Push
```bash
# Push ke GitHub
git push -u origin main
```

### Step 4: Verifikasi di GitHub
Buka browser dan cek:
- ✅ README.md tampil dengan baik
- ✅ Notebooks ada
- ✅ Code lengkap
- ❌ File pribadi TIDAK ada

---

## 📊 Comparison Table

| Aspect | GitHub (Mahasiswa) | Lokal (Dosen) |
|--------|-------------------|---------------|
| **Purpose** | Hands-on learning | Teaching preparation |
| **Focus** | Code & Practice | Planning & Strategy |
| **Files** | ~25-30 files | ~40-50 files |
| **Documentation** | Minimal, practical | Detailed, comprehensive |
| **Access** | Public/Students | Private/Instructor |
| **Updates** | When code changes | Continuous |

---

## 💡 Best Practices

### Untuk Dosen:

1. **Keep Separation Clear**
   - Teaching materials di lokal saja
   - Code dan notebooks di GitHub
   - Update .gitignore jika ada file baru

2. **Update Strategy**
   ```bash
   # Update code untuk mahasiswa
   git add backend/ frontend/ notebooks/
   git commit -m "Update: improve NCF model"
   git push
   
   # Update teaching materials (lokal saja)
   # Edit TEACHING_GUIDE.md
   # Tidak perlu push
   ```

3. **Backup Private Files**
   - Backup folder PRIVATE/ secara terpisah
   - Use cloud storage (Google Drive, OneDrive)
   - Version control dengan Git private repo (optional)

### Untuk Mahasiswa:

1. **Clone Repository**
   ```bash
   git clone https://github.com/username/deep-learning-recsys.git
   ```

2. **Focus on Learning**
   - Run aplikasi
   - Complete notebooks
   - Experiment dengan code
   - Ask questions via GitHub Issues

3. **Contribute (Optional)**
   - Fork repository
   - Make improvements
   - Submit Pull Request

---

## 🔄 Maintenance

### Weekly:
- [ ] Update code jika ada bug fixes
- [ ] Update notebooks jika ada improvements
- [ ] Push ke GitHub

### Monthly:
- [ ] Review teaching materials (lokal)
- [ ] Update assessment rubrics (lokal)
- [ ] Backup private files

### Semester:
- [ ] Major updates ke curriculum
- [ ] New features atau models
- [ ] Student feedback integration

---

## ✅ Checklist Sebelum Push

- [ ] .gitignore configured
- [ ] README.md updated (student-friendly)
- [ ] All notebooks tested
- [ ] Code runs without errors
- [ ] No private files in staging
- [ ] No sensitive data (API keys, passwords)
- [ ] No large files (>100MB)
- [ ] Documentation clear and concise

---

## 📞 Quick Reference

### Check what will be pushed:
```bash
git status
git diff --cached
```

### Remove file from staging:
```bash
git reset HEAD filename.md
```

### Add file to .gitignore after commit:
```bash
echo "PRIVATE_FILE.md" >> .gitignore
git rm --cached PRIVATE_FILE.md
git commit -m "Remove private file"
git push
```

---

**Dengan pemisahan ini, mahasiswa mendapat materi hands-on yang fokus, dan Anda tetap punya teaching materials lengkap di lokal! 🎓**
