import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

class MusicNeuralCollaborativeFiltering(keras.Model):
    """
    Neural Collaborative Filtering untuk Rekomendasi Musik
    
    Fitur khusus untuk musik:
    - Genre embedding
    - Artist embedding
    - Audio features (tempo, energy, danceability)
    """
    
    def __init__(self, num_users, num_songs, num_genres, num_artists, 
                 embedding_dim=64, audio_feature_dim=10):
        super(MusicNeuralCollaborativeFiltering, self).__init__()
        
        self.num_users = num_users
        self.num_songs = num_songs
        
        # User embeddings
        self.user_embedding_gmf = layers.Embedding(
            num_users, embedding_dim, name='user_embedding_gmf'
        )
        self.user_embedding_mlp = layers.Embedding(
            num_users, embedding_dim, name='user_embedding_mlp'
        )
        
        # Song embeddings
        self.song_embedding_gmf = layers.Embedding(
            num_songs, embedding_dim, name='song_embedding_gmf'
        )
        self.song_embedding_mlp = layers.Embedding(
            num_songs, embedding_dim, name='song_embedding_mlp'
        )
        
        # Genre embedding (untuk content-based features)
        self.genre_embedding = layers.Embedding(
            num_genres, 32, name='genre_embedding'
        )
        
        # Artist embedding
        self.artist_embedding = layers.Embedding(
            num_artists, 32, name='artist_embedding'
        )
        
        # Audio features processing
        self.audio_dense = layers.Dense(32, activation='relu', name='audio_features')
        
        # MLP layers
        self.mlp = keras.Sequential([
            layers.Dense(256, activation='relu'),
            layers.BatchNormalization(),
            layers.Dropout(0.3),
            layers.Dense(128, activation='relu'),
            layers.BatchNormalization(),
            layers.Dropout(0.3),
            layers.Dense(64, activation='relu')
        ], name='mlp_network')
        
        # Output layer
        self.output_layer = layers.Dense(1, activation='sigmoid', name='output')
    
    def call(self, inputs, training=False):
        user_input, song_input, genre_input, artist_input, audio_features = inputs
        
        # GMF path (Generalized Matrix Factorization)
        user_vec_gmf = self.user_embedding_gmf(user_input)
        song_vec_gmf = self.song_embedding_gmf(song_input)
        gmf_vector = tf.multiply(user_vec_gmf, song_vec_gmf)
        
        # MLP path with content features
        user_vec_mlp = self.user_embedding_mlp(user_input)
        song_vec_mlp = self.song_embedding_mlp(song_input)
        genre_vec = self.genre_embedding(genre_input)
        artist_vec = self.artist_embedding(artist_input)
        audio_vec = self.audio_dense(audio_features)
        
        # Concatenate all features
        mlp_input = tf.concat([
            user_vec_mlp, 
            song_vec_mlp, 
            genre_vec, 
            artist_vec, 
            audio_vec
        ], axis=-1)
        
        mlp_vector = self.mlp(mlp_input, training=training)
        
        # Combine GMF and MLP
        concat_vector = tf.concat([gmf_vector, mlp_vector], axis=-1)
        
        # Output
        output = self.output_layer(concat_vector)
        
        return output
    
    def get_config(self):
        return {
            'num_users': self.num_users,
            'num_songs': self.num_songs
        }
