# 📥 Clone dan Jalankan di Komputer Anda

## Panduan Cepat untuk Mahasiswa

---

## 📋 Yang Anda Butuhkan

- **Git** - Download: https://git-scm.com/downloads
- **Python 3.8+** - Download: https://www.python.org/downloads/
- **Web Browser** - Chrome, Firefox, atau Edge

---

## 🚀 3 Langkah Mudah

### 1️⃣ Clone Repository

```bash
git clone https://github.com/username/deep-learning-recsys.git
cd deep-learning-recsys
```

### 2️⃣ Install Dependencies

```bash
pip install -r backend/requirements.txt
```

### 3️⃣ Run Aplikasi

```bash
# Windows
START_ALL.bat

# Linux/Mac
python run_backend.py &
python run_frontend.py &
```

---

## 🌐 Akses Aplikasi

- **Web Interface**: http://localhost:3000
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

---

## 📓 Jupyter Notebooks

```bash
# Install Jupyter
pip install jupyter tensorflow matplotlib seaborn

# Run notebooks
jupyter notebook notebooks/
```

**Urutan Belajar:**
1. `01_neural_network_basics.ipynb` (30 min)
2. `02_neural_collaborative_filtering.ipynb` (40 min)
3. `03_vae_collaborative_filtering.ipynb` (40 min)
4. `04_music_recommendation_case_study.ipynb` (40 min)

---

## 🐛 Troubleshooting

### Error: "git: command not found"
Install Git dari https://git-scm.com/downloads

### Error: "python: command not found"
Gunakan `py` instead:
```bash
py --version
py run_backend.py
```

### Error: "Module not found"
```bash
pip install -r backend/requirements.txt
```

### Error: "Port already in use"
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

---

## 📞 Bantuan

- **Issues**: Buka issue di GitHub
- **Dokumentasi**: Baca README.md
- **Email**: contact@example.com

---

**Selamat Belajar! 🎓**
