import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

class VAECollaborativeFiltering(keras.Model):
    """
    Variational Autoencoder for Collaborative Filtering
    
    Komponen:
    1. Encoder: user-item interactions -> latent distribution
    2. Sampling layer: reparameterization trick
    3. Decoder: latent representation -> reconstructed interactions
    """
    
    def __init__(self, num_items, latent_dim=200, encoder_dims=[600, 400], decoder_dims=[400, 600]):
        super(VAECollaborativeFiltering, self).__init__()
        
        self.num_items = num_items
        self.latent_dim = latent_dim
        
        # Encoder
        self.encoder_layers = []
        for dim in encoder_dims:
            self.encoder_layers.append(layers.Dense(dim, activation='tanh'))
        
        # Latent space
        self.z_mean = layers.Dense(latent_dim, name='z_mean')
        self.z_log_var = layers.Dense(latent_dim, name='z_log_var')
        
        # Decoder
        self.decoder_layers = []
        for dim in decoder_dims:
            self.decoder_layers.append(layers.Dense(dim, activation='tanh'))
        
        self.output_layer = layers.Dense(num_items, activation='sigmoid')
    
    def encode(self, x):
        """Encoder: input -> latent distribution parameters"""
        h = x
        for layer in self.encoder_layers:
            h = layer(h)
        
        z_mean = self.z_mean(h)
        z_log_var = self.z_log_var(h)
        
        return z_mean, z_log_var
    
    def reparameterize(self, z_mean, z_log_var):
        """Reparameterization trick"""
        batch_size = tf.shape(z_mean)[0]
        epsilon = tf.random.normal(shape=(batch_size, self.latent_dim))
        return z_mean + tf.exp(0.5 * z_log_var) * epsilon
    
    def decode(self, z):
        """Decoder: latent representation -> reconstructed output"""
        h = z
        for layer in self.decoder_layers:
            h = layer(h)
        
        return self.output_layer(h)
    
    def call(self, inputs, training=False):
        z_mean, z_log_var = self.encode(inputs)
        z = self.reparameterize(z_mean, z_log_var)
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
            'num_items': self.num_items,
            'latent_dim': self.latent_dim
        }
