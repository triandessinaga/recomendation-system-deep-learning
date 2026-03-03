# 🎵 Panduan Sistem Rekomendasi Musik

## Overview

Sistem rekomendasi musik telah ditambahkan sebagai studi kasus tambahan dengan model terpisah dari rekomendasi film. Sistem ini menggunakan pendekatan hybrid yang menggabungkan collaborative filtering dengan content-based features.

---

## 🎯 Fitur Khusus Musik

### 1. Audio Features
Sistem menggunakan 10 audio features seperti Spotify:
- **Tempo**: BPM (beats per minute)
- **Energy**: Intensitas dan aktivitas (0-1)
- **Danceability**: Seberapa cocok untuk menari (0-1)
- **Valence**: Positiveness/mood (0-1)
- **Acousticness**: Tingkat akustik (0-1)
- **Instrumentalness**: Tingkat instrumental (0-1)
- **Liveness**: Deteksi live performance (0-1)
- **Speechiness**: Deteksi spoken words (0-1)
- **Loudness**: Volume dalam dB
- **Duration**: Durasi lagu dalam detik

### 2. Metadata
- **Title**: Judul lagu
- **Artist**: Nama artis
- **Genre**: Genre musik (20 genre)
- **Play Count**: Jumlah pemutaran
- **Listen Duration**: Persentase lagu yang didengarkan

---

## 🚀 Cara Menggunakan

### Via Web Interface

1. **Buka Browser**: http://localhost:3000

2. **Pilih Domain**:
   - Klik tombol **"🎵 Music"** di header
   - Header akan berubah menjadi "🎵 Deep Learning Music Recommendation"

3. **Pilih Model**:
   - NCF (Neural Collaborative Filtering) ⭐ Recommended
   - VAE (Variational Autoencoder)
   - Wide & Deep

4. **Get Recommendations**:
   - Masukkan User ID (contoh: 123)
   - Klik "Get Recommendations"
   - Lihat Top 10 lagu dengan artist dan genre!

### Via API

```bash
# PowerShell
$body = @{
    user_id = 123
    top_k = 10
    model_type = 'ncf'
    domain = 'music'
} | ConvertTo-Json

curl -Method POST -Uri http://localhost:8000/recommend `
  -Body $body `
  -ContentType 'application/json'
```

**Response:**
```json
{
  "user_id": 123,
  "recommendations": [
    {
      "item_id": 0,
      "score": 0.9234,
      "title": "Bohemian Rhapsody",
      "artist": "Queen",
      "genre": "Rock",
      "type": "music"
    }
  ],
  "domain": "music"
}
```

---

## 🏗️ Arsitektur Model

### Music NCF (Neural Collaborative Filtering)

```
Input:
├── User ID
├── Song ID
├── Genre ID
├── Artist ID
└── Audio Features (10 dimensions)

Architecture:
├── GMF Path (Generalized Matrix Factorization)
│   ├── User Embedding (64 dim)
│   ├── Song Embedding (64 dim)
│   └── Element-wise Multiply
│
├── MLP Path
│   ├── User Embedding (64 dim)
│   ├── Song Embedding (64 dim)
│   ├── Genre Embedding (32 dim)
│   ├── Artist Embedding (32 dim)
│   ├── Audio Features Dense (32 dim)
│   ├── Concatenate All
│   └── MLP Layers (256 → 128 → 64)
│
└── Output
    ├── Concatenate GMF + MLP
    └── Dense(1, sigmoid) → Prediction
```

### Music VAE (Variational Autoencoder)

```
Input:
├── User Listening History (sparse vector)
└── Audio Features (optional)

Encoder:
├── Dense(600, tanh)
├── Dense(400, tanh)
├── Audio Encoder (64, relu) [optional]
├── z_mean (latent_dim)
└── z_log_var (latent_dim)

Sampling:
└── z = μ + σ * ε (reparameterization trick)

Decoder:
├── Dense(400, tanh)
├── Dense(600, tanh)
└── Dense(num_songs, sigmoid) → Reconstructed

Loss:
├── Reconstruction Loss (binary crossentropy)
└── KL Divergence Loss
```

---

## 📊 Dataset

### Synthetic Music Dataset

**Statistics:**
- Users: 1,000
- Songs: 5,000
- Genres: 20
- Artists: 500
- Interactions: ~50,000

**Genres:**
Pop, Rock, Hip Hop, Electronic, Jazz, Classical, R&B, Country, Metal, Indie, Folk, Blues, Reggae, Latin, K-Pop, EDM, Soul, Punk, Disco, Funk

---

## 📚 Jupyter Notebook

### Studi Kasus Lengkap

File: `notebooks/04_music_recommendation_case_study.ipynb`

**Konten (60 menit):**

1. **Generate Dataset Musik**
   - Song metadata dengan audio features
   - User listening history
   - Play counts dan duration

2. **Exploratory Data Analysis**
   - Distribution analysis
   - Audio features visualization
   - User behavior patterns

3. **Data Preprocessing**
   - Feature scaling
   - Train-test split
   - Input preparation

4. **Build Music NCF Model**
   - Model architecture
   - Compilation
   - Training

5. **Generate Recommendations**
   - Personalized recommendations
   - Audio features consideration
   - Top-K selection

6. **Visualization**
   - Recommendation scores
   - Audio features heatmap
   - User comparison

7. **Evaluation**
   - Metrics calculation
   - Model comparison
   - Insights

**Cara Menjalankan:**
```bash
# Install dependencies
pip install jupyter tensorflow matplotlib seaborn

# Start Jupyter
jupyter notebook notebooks/04_music_recommendation_case_study.ipynb
```

---

## 🔬 Perbedaan dengan Rekomendasi Film

| Aspek | Film | Musik |
|-------|------|-------|
| **Konsumsi** | Sekali tonton | Berulang kali |
| **Durasi** | 90-180 menit | 3-5 menit |
| **Features** | Genre, director, cast | Audio features, tempo, energy |
| **Context** | Mood, waktu luang | Mood, aktivitas, waktu |
| **Discovery** | Lebih konservatif | Lebih eksploratif |
| **Feedback** | Explicit (rating) | Implicit (play count) |
| **Sequence** | Jarang | Playlist, session |

---

## 🎓 Use Cases

### 1. Personalized Playlists
Generate playlist berdasarkan user preference dan audio features

### 2. Mood-Based Recommendations
Rekomendasi berdasarkan mood (energy, valence)

### 3. Activity-Based
- Workout: High energy, high tempo
- Study: Low energy, instrumental
- Party: High danceability

### 4. Discovery
Rekomendasi lagu baru dengan audio features similar

### 5. Artist Radio
Lagu-lagu similar dari artist berbeda

---

## 🔧 File Structure

```
backend/
├── models/
│   ├── music_ncf.py          # Music NCF model ✅ NEW
│   └── music_vae.py          # Music VAE model ✅ NEW
├── data/
│   └── music_dataset.py      # Music dataset generator ✅ NEW
└── main.py                   # Updated with music endpoints

notebooks/
└── 04_music_recommendation_case_study.ipynb  ✅ NEW

frontend/
└── index.html                # Updated with music tab
```

---

## 🧪 Testing

### Test Music Recommendations

**Via Web:**
1. Buka http://localhost:3000
2. Klik "🎵 Music"
3. Input User ID: 123
4. Klik "Get Recommendations"

**Via API:**
```bash
curl -X POST http://localhost:8000/recommend \
  -H "Content-Type: application/json" \
  -d '{"user_id":123,"top_k":10,"model_type":"ncf","domain":"music"}'
```

**Expected Response:**
```json
{
  "user_id": 123,
  "recommendations": [
    {
      "item_id": 0,
      "score": 0.95,
      "title": "Bohemian Rhapsody",
      "artist": "Queen",
      "genre": "Rock",
      "type": "music"
    }
  ],
  "domain": "music"
}
```

---

## 📈 Future Enhancements

### 1. Sequential Recommendations
- RNN/LSTM untuk playlist generation
- Session-based recommendations
- Next song prediction

### 2. Context-Aware
- Time of day
- Location
- Activity (workout, study, party)
- Weather

### 3. Social Features
- Friend recommendations
- Collaborative playlists
- Trending songs

### 4. Advanced Audio Analysis
- Deep audio features dengan CNN
- Similarity based on audio waveform
- Genre classification

### 5. Cold Start Solutions
- Content-based untuk lagu baru
- Popularity-based fallback
- Hybrid approach

---

## 💡 Tips Penggunaan

### Untuk Mahasiswa
1. Mulai dengan notebook 04 untuk memahami workflow
2. Bandingkan hasil NCF vs VAE
3. Eksperimen dengan audio features
4. Implementasikan evaluation metrics

### Untuk Dosen
1. Demo web interface dengan kedua domain
2. Jelaskan perbedaan film vs musik
3. Diskusikan audio features importance
4. Live coding dengan notebook 04

### Untuk Developer
1. Extend dengan real dataset (Spotify, Last.fm)
2. Implementasikan sequential models
3. Add context-aware features
4. Deploy dengan real-time inference

---

## 📖 Referensi

### Papers
- "Neural Collaborative Filtering" (He et al., 2017)
- "Variational Autoencoders for Collaborative Filtering" (Liang et al., 2018)
- "Deep Content-Based Music Recommendation" (Van den Oord et al., 2013)

### Datasets
- **Spotify Million Playlist Dataset**: https://www.aicrowd.com/challenges/spotify-million-playlist-dataset-challenge
- **Last.fm Dataset**: http://millionsongdataset.com/lastfm/
- **Million Song Dataset**: http://millionsongdataset.com/

### APIs
- **Spotify Web API**: https://developer.spotify.com/documentation/web-api/
- **Last.fm API**: https://www.last.fm/api

---

## ✅ Summary

**Yang Sudah Ditambahkan:**
- ✅ Music NCF model dengan audio features
- ✅ Music VAE model
- ✅ Music dataset generator
- ✅ Web interface dengan tab Music
- ✅ API endpoint untuk music domain
- ✅ Jupyter notebook studi kasus lengkap
- ✅ Dokumentasi komprehensif

**Cara Menggunakan:**
1. Buka http://localhost:3000
2. Klik tab "🎵 Music"
3. Pilih model dan get recommendations!

**Kode Terpisah:**
- Model musik di `backend/models/music_*.py`
- Dataset musik di `backend/data/music_dataset.py`
- Tidak mengganggu kode film yang sudah ada

---

**🎵 Selamat mencoba sistem rekomendasi musik!**
