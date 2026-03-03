# Setup Guide - Deep Learning Recommendation System

## 🚀 Quick Start

### Prerequisites
- Python 3.8 atau lebih tinggi
- Node.js 16+ (untuk frontend)
- Docker & Docker Compose (optional)
- AWS Account (untuk deployment)

## 📦 Installation

### Option 1: Docker (Recommended)

```bash
# Clone repository
git clone <repository-url>
cd deep-learning-recsys

# Start semua services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f backend
```

Access aplikasi:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- PostgreSQL: localhost:5432
- Redis: localhost:6379

### Option 2: Manual Setup

#### Backend Setup

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run backend
cd backend
python main.py
```

#### Frontend Setup

```bash
# Install dependencies
cd frontend
npm install

# Start development server
npm start
```

#### Database Setup

```bash
# Install PostgreSQL
# Windows: Download dari postgresql.org
# Linux: sudo apt-get install postgresql

# Create database
psql -U postgres
CREATE DATABASE recsys;

# Install Redis
# Windows: Download dari redis.io
# Linux: sudo apt-get install redis-server
```

## 📊 Download Dataset

### MovieLens Dataset

```bash
# MovieLens 100K (untuk pembelajaran)
wget http://files.grouplens.org/datasets/movielens/ml-100k.zip
unzip ml-100k.zip -d data/

# MovieLens 25M (untuk production)
wget http://files.grouplens.org/datasets/movielens/ml-25m.zip
unzip ml-25m.zip -d data/
```

### Amazon Product Reviews

```bash
# Download dari: https://nijianmo.github.io/amazon/index.html
# Pilih category yang diinginkan
```

## 🎓 Menjalankan Jupyter Notebooks

```bash
# Install Jupyter
pip install jupyter

# Start Jupyter
jupyter notebook notebooks/

# Atau gunakan JupyterLab
pip install jupyterlab
jupyter lab notebooks/
```

Notebooks yang tersedia:
1. `01_neural_network_basics.ipynb` - Fondasi neural network
2. `02_neural_collaborative_filtering.ipynb` - NCF implementation
3. `03_vae_collaborative_filtering.ipynb` - VAE-CF implementation

## ☁️ AWS Setup

### 1. Install AWS CLI

```bash
# Windows
msiexec.exe /i https://awscli.amazonaws.com/AWSCLIV2.msi

# Linux
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install

# Configure
aws configure
```

### 2. Setup SageMaker

```bash
# Install SageMaker SDK
pip install sagemaker

# Create S3 bucket
aws s3 mb s3://my-recsys-models

# Create IAM role untuk SageMaker
# Gunakan AWS Console atau CLI
```

### 3. Deploy Model

```python
from aws.sagemaker_deployment import RecommenderDeployment

deployer = RecommenderDeployment(
    role_arn="arn:aws:iam::ACCOUNT_ID:role/SageMakerRole"
)

# Upload dan deploy
model_uri = deployer.upload_model_to_s3(
    local_model_path="models/ncf_model.tar.gz",
    bucket_name="my-recsys-models",
    s3_key="models/ncf/model.tar.gz"
)

predictor = deployer.deploy_tensorflow_model(model_uri)
```

## 🧪 Testing

### Test Backend API

```bash
# Test health endpoint
curl http://localhost:8000/

# Test models list
curl http://localhost:8000/models

# Test training (POST)
curl -X POST http://localhost:8000/train \
  -H "Content-Type: application/json" \
  -d '{"model_type":"ncf","dataset":"movielens","epochs":10}'

# Test recommendations
curl -X POST http://localhost:8000/recommend \
  -H "Content-Type: application/json" \
  -d '{"user_id":1,"top_k":10,"model_type":"ncf"}'
```

### Run Unit Tests

```bash
# Install pytest
pip install pytest

# Run tests
pytest tests/
```

## 🐛 Troubleshooting

### Issue: TensorFlow GPU tidak terdeteksi

```python
import tensorflow as tf
print("GPU Available:", tf.config.list_physical_devices('GPU'))

# Install CUDA dan cuDNN jika diperlukan
# https://www.tensorflow.org/install/gpu
```

### Issue: Port sudah digunakan

```bash
# Windows - kill process di port 8000
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

### Issue: Docker container tidak start

```bash
# Check logs
docker-compose logs

# Rebuild containers
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Issue: Out of Memory saat training

```python
# Reduce batch size
batch_size = 128  # instead of 256

# Use gradient accumulation
# Enable mixed precision training
```

## 📚 Next Steps

1. Jalankan notebook `01_neural_network_basics.ipynb`
2. Pelajari implementasi NCF di `02_neural_collaborative_filtering.ipynb`
3. Eksperimen dengan VAE-CF
4. Deploy model ke AWS
5. Kembangkan web application

## 🔗 Useful Links

- TensorFlow Documentation: https://www.tensorflow.org/
- FastAPI Documentation: https://fastapi.tiangolo.com/
- React Documentation: https://react.dev/
- AWS SageMaker: https://aws.amazon.com/sagemaker/
- MovieLens Dataset: https://grouplens.org/datasets/movielens/

## 💬 Support

Jika mengalami masalah:
1. Check dokumentasi di `MATERI_PEMBELAJARAN.md`
2. Review error logs
3. Konsultasi dengan dosen/asisten
