import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

class MusicVAECollaborativeFiltering(keras.Model):
    """
    Variational Autoencoder untuk Rekomendasi Musik
    
    Input: User listening history + audio features
    Output: Predicted song preferences
    """
    
    def __init__(self, num_songs, latent_dim=200, audio_feature_dim=10):
        super(MusicVAECollaborativeFiltering, self).__init__()
        
        self.num_songs = num_songs
        self.latent_dim = latent_dim
        self.audio_feature_dim = audio_feature_dim
        
        # Encoder for listening history
        self.encoder_h1 = layers.Dense(600, activation='tanh', name='encoder_h1')
        self.encoder_h2 = layers.Dense(400, activation='tanh', name='encoder_h2')
        
        # Audio features encoder
        self.audio_encoder = layers.Dense(64, activation='relu', name='audio_encoder')
        
        # Latent space
        self.z_mean = layers.Dense(latent_dim, name='z_mean')
        self.z_log_var = layers.Dense(latent_dim, name='z_log_var')
        
        # Decoder
        self.decoder_h1 = layers.Dense(400, activation='tanh', name='decoder_h1')
        self.decoder_h2 = layers.Dense(600, activation='tanh', name='decoder_h2')
        self.decoder_out = layers.Dense(num_songs, activation='sigmoid', name='decoder_out')
    
    def encode(self, listening_history, audio_features=None):
        """Encode user listening history to latent distribution"""
        h = self.encoder_h1(listening_history)
        h = self.encoder_h2(h)
        
        # Optionally incorporate audio features
        if audio_features is not None:
            audio_h = self.audio_encoder(audio_features)
            h = tf.concat([h, audio_h], axis=-1)
        
        z_mean = self.z_mean(h)
        z_log_var = self.z_log_var(h)
        
        return z_mean, z_log_var
    
    def reparameterize(self, z_mean, z_log_var):
        """Reparameterization trick for VAE"""
        batch_size = tf.shape(z_mean)[0]
        epsilon = tf.random.normal(shape=(batch_size, self.latent_dim))
        return z_mean + tf.exp(0.5 * z_log_var) * epsilon
    
    def decode(self, z):
        """Decode latent representation to song preferences"""
        h = self.decoder_h1(z)
        h = self.decoder_h2(h)
        return self.decoder_out(h)
    
    def call(self, inputs, training=False):
        if isinstance(inputs, tuple):
            listening_history, audio_features = inputs
        else:
            listening_history = inputs
            audio_features = None
        
        # Encode
        z_mean, z_log_var = self.encode(listening_history, audio_features)
        
        # Sample
        z = self.reparameterize(z_mean, z_log_var)
        
        # Decode
        reconstructed = self.decode(z)
        
        # Add KL divergence loss
        if training:
            kl_loss = -0.5 * tf.reduce_mean(
                1 + z_log_var - tf.square(z_mean) - tf.exp(z_log_var)
            )
            self.add_loss(kl_loss)
        
        return reconstructed
    
    def get_config(self):
        return {
            'num_songs': self.num_songs,
            'latent_dim': self.latent_dim
        }
