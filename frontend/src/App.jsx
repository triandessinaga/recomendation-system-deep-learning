import React, { useState } from 'react';
import './App.css';

function App() {
  const [selectedModel, setSelectedModel] = useState('ncf');
  const [trainingStatus, setTrainingStatus] = useState(null);
  const [recommendations, setRecommendations] = useState([]);
  const [userId, setUserId] = useState('');

  const models = [
    { id: 'ncf', name: 'Neural Collaborative Filtering', description: 'Kombinasi GMF dan MLP untuk collaborative filtering' },
    { id: 'vae', name: 'Variational Autoencoder', description: 'VAE untuk user-item interaction reconstruction' },
    { id: 'wide_deep', name: 'Wide & Deep', description: 'Kombinasi linear dan deep learning' },
    { id: 'dlrm', name: 'DLRM', description: 'Deep Learning Recommendation Model dari Facebook' }
  ];

  const handleTrain = async () => {
    setTrainingStatus('training');
    
    try {
      const response = await fetch('http://localhost:8000/train', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          model_type: selectedModel,
          dataset: 'movielens',
          epochs: 10,
          batch_size: 256,
          learning_rate: 0.001
        })
      });
      
      const data = await response.json();
      setTrainingStatus('completed');
      console.log('Training started:', data);
    } catch (error) {
      setTrainingStatus('error');
      console.error('Training error:', error);
    }
  };

  const handleGetRecommendations = async () => {
    try {
      const response = await fetch('http://localhost:8000/recommend', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: parseInt(userId),
          top_k: 10,
          model_type: selectedModel
        })
      });
      
      const data = await response.json();
      setRecommendations(data.recommendations);
    } catch (error) {
      console.error('Recommendation error:', error);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>🎬 Deep Learning Recommendation System</h1>
        <p>Sistem Rekomendasi Berbasis Neural Network</p>
      </header>

      <div className="container">
        <section className="model-selection">
          <h2>Pilih Model</h2>
          <div className="model-grid">
            {models.map(model => (
              <div
                key={model.id}
                className={`model-card ${selectedModel === model.id ? 'selected' : ''}`}
                onClick={() => setSelectedModel(model.id)}
              >
                <h3>{model.name}</h3>
                <p>{model.description}</p>
              </div>
            ))}
          </div>
        </section>

        <section className="training-section">
          <h2>Training</h2>
          <button onClick={handleTrain} disabled={trainingStatus === 'training'}>
            {trainingStatus === 'training' ? 'Training...' : 'Start Training'}
          </button>
          {trainingStatus && (
            <div className={`status ${trainingStatus}`}>
              Status: {trainingStatus}
            </div>
          )}
        </section>

        <section className="recommendation-section">
          <h2>Get Recommendations</h2>
          <div className="input-group">
            <input
              type="number"
              placeholder="User ID"
              value={userId}
              onChange={(e) => setUserId(e.target.value)}
            />
            <button onClick={handleGetRecommendations}>
              Get Recommendations
            </button>
          </div>

          {recommendations.length > 0 && (
            <div className="recommendations">
              <h3>Top 10 Recommendations:</h3>
              <ul>
                {recommendations.map((rec, idx) => (
                  <li key={idx}>
                    <span className="rank">{idx + 1}</span>
                    <span className="title">{rec.title}</span>
                    <span className="score">{rec.score.toFixed(4)}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}
        </section>
      </div>
    </div>
  );
}

export default App;
