from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import random

app = FastAPI(title="Deep Learning Recommendation System API")

# Mock data untuk demo - Movies
MOVIE_TITLES = [
    "The Shawshank Redemption", "The Godfather", "The Dark Knight",
    "Pulp Fiction", "Forrest Gump", "Inception", "Fight Club",
    "The Matrix", "Goodfellas", "The Lord of the Rings",
    "Star Wars", "Interstellar", "The Silence of the Lambs",
    "Saving Private Ryan", "The Green Mile", "Gladiator",
    "The Prestige", "The Departed", "Whiplash", "The Lion King"
]

# Mock data untuk demo - Music
MUSIC_TITLES = [
    "Bohemian Rhapsody", "Imagine", "Stairway to Heaven", "Hotel California",
    "Smells Like Teen Spirit", "Billie Jean", "Hey Jude", "Sweet Child O' Mine",
    "Wonderwall", "Lose Yourself", "Shape of You", "Blinding Lights",
    "Rolling in the Deep", "Someone Like You", "Uptown Funk", "Happy",
    "Thinking Out Loud", "Perfect", "Despacito", "Old Town Road"
]

MUSIC_ARTISTS = [
    "Queen", "John Lennon", "Led Zeppelin", "Eagles", "Nirvana",
    "Michael Jackson", "The Beatles", "Guns N' Roses", "Oasis", "Eminem",
    "Ed Sheeran", "The Weeknd", "Adele", "Bruno Mars", "Pharrell Williams"
]

MUSIC_GENRES = [
    "Rock", "Pop", "Hip Hop", "R&B", "Electronic", "Jazz", "Classical",
    "Country", "Indie", "Metal", "Folk", "Blues", "Reggae", "Latin", "K-Pop"
]

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response Models
class TrainingRequest(BaseModel):
    model_type: str  # 'ncf', 'vae', 'wide_deep', 'dlrm'
    dataset: str
    domain: str = 'movie'  # 'movie' or 'music'
    epochs: int = 10
    batch_size: int = 256
    learning_rate: float = 0.001

class RecommendationRequest(BaseModel):
    user_id: int
    top_k: int = 10
    model_type: str = 'ncf'
    domain: str = 'movie'  # 'movie' or 'music'

class RecommendationResponse(BaseModel):
    user_id: int
    recommendations: List[dict]
    domain: str

@app.get("/")
async def root():
    return {
        "message": "Deep Learning Recommendation System API",
        "version": "1.0.0",
        "models": ["NCF", "VAE-CF", "Wide & Deep", "DLRM"]
    }

@app.get("/models")
async def list_models():
    """List available recommendation models"""
    return {
        "models": [
            {
                "id": "ncf",
                "name": "Neural Collaborative Filtering",
                "description": "Neural network for collaborative filtering with embeddings and MLP",
                "domains": ["movie", "music"]
            },
            {
                "id": "vae",
                "name": "Variational Autoencoder",
                "description": "VAE-based collaborative filtering for user-item interactions",
                "domains": ["movie", "music"]
            },
            {
                "id": "wide_deep",
                "name": "Wide & Deep",
                "description": "Combined linear and deep learning model",
                "domains": ["movie", "music"]
            },
            {
                "id": "dlrm",
                "name": "Deep Learning Recommendation Model",
                "description": "Facebook's DLRM with explicit feature interactions",
                "domains": ["movie"]
            }
        ]
    }

@app.post("/train")
async def train_model(request: TrainingRequest):
    """Start model training"""
    
    # Determine dataset info based on domain
    if request.domain == 'music':
        dataset_info = {
            "name": "Music Dataset",
            "description": "5,000 songs with audio features",
            "items": "5,000 songs",
            "features": "tempo, energy, danceability, genre, artist"
        }
    else:
        dataset_info = {
            "name": "MovieLens",
            "description": "Movie ratings dataset",
            "items": "movies",
            "features": "genre, ratings"
        }
    
    return {
        "status": "training_started",
        "job_id": f"job_{random.randint(1000, 9999)}",
        "model_type": request.model_type,
        "dataset": request.dataset,
        "domain": request.domain,
        "dataset_info": dataset_info,
        "config": {
            "epochs": request.epochs,
            "batch_size": request.batch_size,
            "learning_rate": request.learning_rate
        }
    }

@app.post("/recommend", response_model=RecommendationResponse)
async def get_recommendations(request: RecommendationRequest):
    """Get recommendations for a user"""
    
    if request.domain == 'music':
        # Generate music recommendations
        mock_recommendations = []
        for i in range(request.top_k):
            mock_recommendations.append({
                "item_id": i,
                "score": random.random(),
                "title": random.choice(MUSIC_TITLES),
                "artist": random.choice(MUSIC_ARTISTS),
                "genre": random.choice(MUSIC_GENRES),
                "type": "music"
            })
    else:
        # Generate movie recommendations (original)
        mock_recommendations = []
        for i in range(request.top_k):
            mock_recommendations.append({
                "item_id": i,
                "score": random.random(),
                "title": random.choice(MOVIE_TITLES),
                "type": "movie"
            })
    
    return RecommendationResponse(
        user_id=request.user_id,
        recommendations=sorted(mock_recommendations, key=lambda x: x["score"], reverse=True),
        domain=request.domain
    )

@app.get("/metrics/{job_id}")
async def get_training_metrics(job_id: str):
    """Get training metrics for a job"""
    return {
        "job_id": job_id,
        "status": "completed",
        "metrics": {
            "loss": 0.234,
            "accuracy": 0.876,
            "precision@10": 0.654,
            "recall@10": 0.543,
            "ndcg@10": 0.789
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
