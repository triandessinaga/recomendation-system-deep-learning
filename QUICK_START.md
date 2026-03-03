# 🚀 Quick Start Guide

## ✅ Sistem Sudah Berjalan!

Kedua server sudah aktif dan siap digunakan:

### 🔧 Backend API (FastAPI)
- **URL**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Status**: ✅ Running

### 🎨 Frontend Web App
- **URL**: http://localhost:3000
- **Status**: ✅ Running

## 📱 Cara Menggunakan

### 1. Buka Web Application
Buka browser dan akses: **http://localhost:3000**

### 2. Pilih Model Deep Learning
Klik salah satu dari 4 model yang tersedia:
- **NCF** (Neural Collaborative Filtering) - Recommended untuk pemula
- **VAE** (Variational Autoencoder)
- **Wide & Deep** - Kombinasi linear dan deep learning
- **DLRM** - Facebook's Deep Learning Recommendation Model

### 3. Start Training (Simulasi)
Klik tombol "Start Training" untuk memulai simulasi training model.

### 4. Dapatkan Rekomendasi
- Masukkan User ID (contoh: 123)
- Klik "Get Recommendations"
- Lihat Top 10 rekomendasi film!

## 🧪 Test API Langsung

### Get Models List
```bash
curl http://localhost:8000/models
```

### Start Training
```bash
curl -X POST http://localhost:8000/train ^
  -H "Content-Type: application/json" ^
  -d "{\"model_type\":\"ncf\",\"dataset\":\"movielens\",\"epochs\":10}"
```

### Get Recommendations
```bash
curl -X POST http://localhost:8000/recommend ^
  -H "Content-Type: application/json" ^
  -d "{\"user_id\":123,\"top_k\":10,\"model_type\":\"ncf\"}"
```

## 📚 Materi Pembelajaran

### Jupyter Notebooks (Untuk Pembelajaran Mendalam)
1. **01_neural_network_basics.ipynb** - Fondasi Neural Network
2. **02_neural_collaborative_filtering.ipynb** - Implementasi NCF dengan MovieLens
3. **03_vae_collaborative_filtering.ipynb** - VAE untuk Rekomendasi

Untuk menjalankan notebooks:
```bash
pip install jupyter tensorflow
jupyter notebook notebooks/
```

### Struktur Project
```
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── models/
│   │   ├── ncf.py             # Neural Collaborative Filtering
│   │   ├── vae_cf.py          # Variational Autoencoder
│   │   └── wide_deep.py       # Wide & Deep model
│   ├── training/
│   │   └── trainer.py         # Training pipeline
│   └── data/
│       └── dataset_loader.py  # Dataset utilities
├── frontend/
│   └── index.html             # Web interface
├── notebooks/                  # Jupyter notebooks
└── aws/
    └── sagemaker_deployment.py # AWS deployment
```

## 🎯 Fitur yang Tersedia

### ✅ Sudah Berjalan
- [x] REST API dengan FastAPI
- [x] Web interface interaktif
- [x] 4 model deep learning (arsitektur)
- [x] Mock recommendations
- [x] Training simulation

### 🔄 Untuk Implementasi Penuh
- [ ] Load MovieLens dataset
- [ ] Training model sebenarnya dengan TensorFlow
- [ ] Evaluation metrics (Precision@K, Recall@K, NDCG)
- [ ] Model persistence (save/load)
- [ ] AWS deployment

## 📖 Materi Sesuai RPS

### Sub-CPMK 2.2: Deep Learning untuk Sistem Rekomendasi

**Belajar Terbimbing (150 menit):**

1. **Neural Collaborative Filtering** ✅
   - Arsitektur GMF + MLP
   - Embedding layers
   - Implementation ready

2. **Autoencoders untuk Rekomendasi** ✅
   - VAE architecture
   - Encoder-decoder pattern
   - Code available

3. **Demo Implementasi** ✅
   - Web application running
   - API endpoints active
   - Interactive testing

**Kegiatan Mandiri:**
1. Eksplorasi TensorFlow/PyTorch - Notebooks tersedia
2. Membaca paper - Referensi di MATERI_PEMBELAJARAN.md
3. Persiapan UTS - Materi lengkap

## 🛑 Stop Servers

Untuk menghentikan servers:
```bash
# Tekan Ctrl+C di terminal yang menjalankan server
# Atau tutup terminal windows
```

## 💡 Tips

1. **Untuk pembelajaran**: Mulai dari notebook 01, lalu 02, lalu 03
2. **Untuk demo**: Gunakan web interface di localhost:3000
3. **Untuk development**: Lihat API docs di localhost:8000/docs
4. **Untuk production**: Ikuti panduan di aws/sagemaker_deployment.py

## 🎓 Next Steps

1. ✅ Sistem sudah berjalan - Coba web interface!
2. 📚 Baca MATERI_PEMBELAJARAN.md untuk teori lengkap
3. 💻 Jalankan Jupyter notebooks untuk hands-on coding
4. 🚀 Deploy ke AWS menggunakan script yang tersedia

## ❓ Troubleshooting

**Port sudah digunakan?**
```bash
# Ganti port di start_backend.bat atau start_frontend.bat
```

**API tidak response?**
```bash
# Check apakah backend masih running
curl http://localhost:8000/
```

**Ingin install TensorFlow untuk training real?**
```bash
pip install tensorflow
# Lalu jalankan notebooks
```

---

**Selamat Belajar! 🎉**

Sistem rekomendasi berbasis deep learning Anda sudah siap digunakan untuk pembelajaran dan demo!
