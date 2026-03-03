import pandas as pd
import numpy as np
from typing import Tuple, Dict
import random

class MusicDatasetGenerator:
    """
    Generator untuk dataset musik sintetis
    Simulasi data seperti Spotify/Last.fm
    """
    
    def __init__(self, num_users=1000, num_songs=5000, num_genres=20, num_artists=500):
        self.num_users = num_users
        self.num_songs = num_songs
        self.num_genres = num_genres
        self.num_artists = num_artists
        
        # Genre names
        self.genres = [
            'Pop', 'Rock', 'Hip Hop', 'Electronic', 'Jazz', 'Classical',
            'R&B', 'Country', 'Metal', 'Indie', 'Folk', 'Blues',
            'Reggae', 'Latin', 'K-Pop', 'EDM', 'Soul', 'Punk', 'Disco', 'Funk'
        ]
        
        # Artist names (simplified)
        self.artists = [f"Artist_{i}" for i in range(num_artists)]
        
        # Song titles
        self.song_titles = self._generate_song_titles()
        
    def _generate_song_titles(self):
        """Generate synthetic song titles"""
        prefixes = ['Love', 'Night', 'Summer', 'Dream', 'Heart', 'Dance', 'Fire', 'Rain']
        suffixes = ['Song', 'Melody', 'Rhythm', 'Beat', 'Vibes', 'Anthem', 'Blues', 'Jam']
        
        titles = []
        for i in range(self.num_songs):
            if i < len(prefixes) * len(suffixes):
                prefix = prefixes[i // len(suffixes)]
                suffix = suffixes[i % len(suffixes)]
                titles.append(f"{prefix} {suffix}")
            else:
                titles.append(f"Song {i}")
        
        return titles
    
    def generate_song_metadata(self) -> pd.DataFrame:
        """Generate song metadata with audio features"""
        
        songs = []
        for song_id in range(self.num_songs):
            # Assign genre and artist
            genre_id = song_id % self.num_genres
            artist_id = song_id % self.num_artists
            
            # Audio features (normalized 0-1)
            # Inspired by Spotify audio features
            audio_features = {
                'tempo': np.random.uniform(60, 200),  # BPM
                'energy': np.random.uniform(0, 1),
                'danceability': np.random.uniform(0, 1),
                'valence': np.random.uniform(0, 1),  # Positiveness
                'acousticness': np.random.uniform(0, 1),
                'instrumentalness': np.random.uniform(0, 1),
                'liveness': np.random.uniform(0, 1),
                'speechiness': np.random.uniform(0, 1),
                'loudness': np.random.uniform(-60, 0),  # dB
                'duration': np.random.uniform(120, 360)  # seconds
            }
            
            songs.append({
                'song_id': song_id,
                'title': self.song_titles[song_id],
                'artist_id': artist_id,
                'artist_name': self.artists[artist_id],
                'genre_id': genre_id,
                'genre_name': self.genres[genre_id],
                **audio_features
            })
        
        return pd.DataFrame(songs)
    
    def generate_listening_history(self, num_interactions=50000) -> pd.DataFrame:
        """Generate user listening history (implicit feedback)"""
        
        interactions = []
        
        for _ in range(num_interactions):
            user_id = np.random.randint(0, self.num_users)
            song_id = np.random.randint(0, self.num_songs)
            
            # Play count (implicit feedback)
            play_count = np.random.choice([1, 2, 3, 5, 10], p=[0.5, 0.25, 0.15, 0.07, 0.03])
            
            # Listening duration (percentage of song played)
            listen_duration = np.random.uniform(0.3, 1.0)
            
            # Timestamp (simplified)
            timestamp = np.random.randint(1, 365)  # Day of year
            
            interactions.append({
                'user_id': user_id,
                'song_id': song_id,
                'play_count': play_count,
                'listen_duration': listen_duration,
                'timestamp': timestamp,
                'implicit_rating': 1  # Binary: user listened to this song
            })
        
        df = pd.DataFrame(interactions)
        
        # Remove duplicates, keep max play_count
        df = df.groupby(['user_id', 'song_id']).agg({
            'play_count': 'sum',
            'listen_duration': 'mean',
            'timestamp': 'max',
            'implicit_rating': 'max'
        }).reset_index()
        
        return df
    
    def get_mock_recommendations(self, user_id: int, top_k: int = 10) -> list:
        """Get mock recommendations for demo"""
        
        # Select random songs
        song_ids = random.sample(range(self.num_songs), min(top_k, self.num_songs))
        
        recommendations = []
        for song_id in song_ids:
            recommendations.append({
                'song_id': song_id,
                'title': self.song_titles[song_id],
                'artist': self.artists[song_id % self.num_artists],
                'genre': self.genres[song_id % self.num_genres],
                'score': random.uniform(0.5, 0.99)
            })
        
        # Sort by score
        recommendations.sort(key=lambda x: x['score'], reverse=True)
        
        return recommendations

# Singleton instance
music_dataset = MusicDatasetGenerator()
