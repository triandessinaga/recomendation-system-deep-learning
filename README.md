# 🎬 Deep Learning Recommendation System

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.95+-green.svg)](https://fastapi.tiangolo.com/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange.svg)](https://www.tensorflow.org/)

Sistem rekomendasi berbasis deep learning untuk film dan musik menggunakan Neural Collaborative Filtering (NCF), Variational Autoencoder (VAE), dan Wide & Deep Learning.

## ✨ Features

- 🎬 **Movie Recommendations** - Rekomendasi film dengan MovieLens dataset
- 🎵 **Music Recommendations** - Rekomendasi musik dengan audio features
- 🧠 **4 Deep Learning Models** - NCF, VAE, Wide & Deep, DLRM
- 🌐 **Web Interface** - Interactive UI untuk testing
- 🔌 **REST API** - FastAPI dengan dokumentasi Swagger
- 📊 **Jupyter Notebooks** - Tutorial dan studi kasus lengkap

---

## 🚀 Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/username/deep-learning-recsys.git
cd deep-learning-recsys
```

### 2. Install Dependencies
```bash
pip install -r backend/requirements.txt
```

### 3. Run Application
```bash
# Windows
START_ALL.bat

# Linux/Mac
python run_backend.py &
python run_frontend.py &
```

### 4. Access Application
- 🌐 **Web Interface**: http://localhost:3000
- 🔌 **API**: http://localhost:8000
- 📖 **API Docs**: http://localhost:8000/docs

---

## � Jupyter Notebooks (Hands-on Learning)

### Notebook 1: Neural Network Basics (30 menit)
```bash
jupyter notebook notebooks/01_neural_network_basics.ipynb
```
**Materi:**
- Perceptron dari scratch
- Multi-Layer Perceptron
- Backpropagation
- Visualisasi training

### Notebook 2: Neural Collaborative Filtering (40 menit)
```bash
jupyter notebook notebooks/02_neural_collaborative_filtering.ipynb
```
**Materi:**
- Load MovieLens dataset
- Implementasi NCF (GMF + MLP)
- Training dan evaluation
- Generate recommendations

### Notebook 3: Variational Autoencoder (40 menit)
```bash
jupyter notebook notebooks/03_vae_collaborative_filtering.ipynb
```
**Materi:**
- Autoencoder architecture
- VAE dengan reparameterization trick
- KL divergence loss
- Comparison dengan NCF

### Notebook 4: Music Recommendation (40 menit)
```bash
jupyter notebook notebooks/04_music_recommendation_case_study.ipynb
```
**Materi:**
- Audio features (tempo, energy, danceability)
- Music NCF model
- Hybrid collaborative + content-based
- Studi kasus nyata

---

## 🏗️ Project Structure

```
deep-learning-recsys/
├── backend/
│   ├── models/
│   │   ├── ncf.py              # Neural Collaborative Filtering
│   │   ├── vae_cf.py           # Variational Autoencoder
│   │   ├── wide_deep.py        # Wide & Deep Learning
│   │   ├── music_ncf.py        # Music NCF
│   │   └── music_vae.py        # Music VAE
│   ├── data/
│   │   ├── dataset_loader.py   # MovieLens loader
│   │   └── music_dataset.py    # Music dataset generator
│   ├── training/
│   │   └── trainer.py          # Training pipeline
│   ├── main.py                 # FastAPI application
│   └── requirements.txt        # Python dependencies
├── frontend/
│   └── index.html              # Web interface
├── notebooks/
│   ├── 01_neural_network_basics.ipynb
│   ├── 02_neural_collaborative_filtering.ipynb
│   ├── 03_vae_collaborative_filtering.ipynb
│   └── 04_music_recommendation_case_study.ipynb
├── aws/
│   └── sagemaker_deployment.py # AWS deployment script
├── run_backend.py              # Backend runner
├── run_frontend.py             # Frontend runner
├── START_ALL.bat               # Windows startup script
└── README.md                   # This file
```

---

## 🎯 How to Use

### Web Interface

1. **Open Browser**: http://localhost:3000

2. **Select Domain**:
   - Click "🎬 Movies" for movie recommendations
   - Click "🎵 Music" for music recommendations

3. **Select Model**:
   - NCF (Neural Collaborative Filtering) - Recommended
   - VAE (Variational Autoencoder)
   - Wide & Deep
   - DLRM

4. **Get Recommendations**:
   - Enter User ID (e.g., 123)
   - Click "Get Recommendations"
   - View Top 10 results!

### API Usage

```bash
# Get recommendations
curl -X POST http://localhost:8000/recommend \
  -H "Content-Type: application/json" \
  -d '{"user_id":123,"top_k":10,"model_type":"ncf","domain":"movie"}'
```

**Response:**
```json
{
  "user_id": 123,
  "recommendations": [
    {
      "item_id": 0,
      "score": 0.95,
      "title": "The Shawshank Redemption"
    }
  ],
  "domain": "movie"
}
```

---

## 📊 Models Overview

### 1. Neural Collaborative Filtering (NCF)
**Architecture**: Embeddings + GMF + MLP

**Use Case**: General recommendations, explicit feedback

**Strengths**:
- Easy to understand
- Fast training
- Good performance

### 2. Variational Autoencoder (VAE)
**Architecture**: Encoder-Decoder with latent space

**Use Case**: Sparse implicit data

**Strengths**:
- Handles missing data well
- Generative model
- Captures uncertainty

### 3. Wide & Deep
**Architecture**: Linear (Wide) + DNN (Deep)

**Use Case**: Production systems

**Strengths**:
- Memorization + Generalization
- Proven in industry (Google)
- Flexible architecture

### 4. DLRM (Deep Learning Recommendation Model)
**Architecture**: Explicit feature interactions

**Use Case**: Large-scale systems

**Strengths**:
- State-of-the-art (Facebook)
- Efficient feature interactions
- Scalable

---

## 🎓 Learning Path

### Week 1: Fundamentals
1. Run web application
2. Complete Notebook 01 (Neural Network Basics)
3. Understand perceptron and MLP

### Week 2: Collaborative Filtering
1. Complete Notebook 02 (NCF)
2. Train model with MovieLens
3. Generate recommendations

### Week 3: Advanced Models
1. Complete Notebook 03 (VAE)
2. Compare NCF vs VAE
3. Implement evaluation metrics

### Week 4: Real-World Application
1. Complete Notebook 04 (Music)
2. Experiment with audio features
3. Build custom recommendation system

---

## 🔧 Installation Details

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git

### Install Python Packages
```bash
pip install fastapi uvicorn pydantic
pip install numpy pandas scikit-learn
pip install jupyter tensorflow matplotlib seaborn
```

### Verify Installation
```bash
python --version
pip list
```

---

## 🐛 Troubleshooting

### Backend not responding?
```bash
# Check if running
curl http://localhost:8000/

# Restart
py run_backend.py
```

### Frontend not loading?
```bash
# Check if running
curl http://localhost:3000/

# Restart
py run_frontend.py
```

### Port already in use?
```bash
# Windows - Kill process
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Module not found?
```bash
pip install -r backend/requirements.txt
```

---

## 📖 Additional Resources

### Datasets
- **MovieLens**: https://grouplens.org/datasets/movielens/
- **Amazon Reviews**: https://nijianmo.github.io/amazon/index.html
- **Spotify Million Playlist**: https://www.aicrowd.com/challenges/spotify-million-playlist-dataset-challenge

### Papers
- **NCF**: "Neural Collaborative Filtering" (He et al., 2017)
- **VAE-CF**: "Variational Autoencoders for Collaborative Filtering" (Liang et al., 2018)
- **Wide & Deep**: "Wide & Deep Learning for Recommender Systems" (Cheng et al., 2016)
- **DLRM**: "Deep Learning Recommendation Model" (Naumov et al., 2019)

### Tutorials
- TensorFlow: https://www.tensorflow.org/tutorials
- FastAPI: https://fastapi.tiangolo.com/tutorial/
- NVIDIA Merlin: https://developer.nvidia.com/nvidia-merlin

---

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

---

## 📄 License

This project is for educational purposes.

---

## 👥 Authors

- **Your Name** - Initial work

---

## 🙏 Acknowledgments

- NVIDIA Deep Learning for Recommender Systems
- MovieLens Dataset by GroupLens
- FastAPI Framework
- TensorFlow Team

---

## 📞 Support

For questions or issues:
- Open an issue on GitHub
- Contact: your-email@example.com

---

**Happy Learning! 🎓**
