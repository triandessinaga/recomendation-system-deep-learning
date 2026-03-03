import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

class NeuralCollaborativeFiltering(keras.Model):
    """
    Neural Collaborative Filtering (NCF) Model
    
    Arsitektur:
    1. Embedding layer untuk user dan item
    2. Matrix Factorization path (GMF)
    3. Multi-Layer Perceptron path (MLP)
    4. Concatenation dan output layer
    """
    
    def __init__(self, num_users, num_items, embedding_dim=64, mlp_layers=[128, 64, 32]):
        super(NeuralCollaborativeFiltering, self).__init__()
        
        self.num_users = num_users
        self.num_items = num_items
        self.embedding_dim = embedding_dim
        
        # GMF Embeddings
        self.user_embedding_gmf = layers.Embedding(
            num_users, embedding_dim,
            embeddings_initializer='he_normal',
            name='user_embedding_gmf'
        )
        self.item_embedding_gmf = layers.Embedding(
            num_items, embedding_dim,
            embeddings_initializer='he_normal',
            name='item_embedding_gmf'
        )
        
        # MLP Embeddings
        self.user_embedding_mlp = layers.Embedding(
            num_users, embedding_dim,
            embeddings_initializer='he_normal',
            name='user_embedding_mlp'
        )
        self.item_embedding_mlp = layers.Embedding(
            num_items, embedding_dim,
            embeddings_initializer='he_normal',
            name='item_embedding_mlp'
        )
        
        # MLP layers
        self.mlp_layers = []
        for units in mlp_layers:
            self.mlp_layers.append(layers.Dense(units, activation='relu'))
            self.mlp_layers.append(layers.Dropout(0.2))
        
        # Output layer
        self.output_layer = layers.Dense(1, activation='sigmoid')
    
    def call(self, inputs, training=False):
        user_input, item_input = inputs
        
        # GMF path
        user_vec_gmf = self.user_embedding_gmf(user_input)
        item_vec_gmf = self.item_embedding_gmf(item_input)
        gmf_vector = tf.multiply(user_vec_gmf, item_vec_gmf)
        
        # MLP path
        user_vec_mlp = self.user_embedding_mlp(user_input)
        item_vec_mlp = self.item_embedding_mlp(item_input)
        mlp_vector = tf.concat([user_vec_mlp, item_vec_mlp], axis=-1)
        
        for layer in self.mlp_layers:
            mlp_vector = layer(mlp_vector, training=training)
        
        # Concatenate GMF and MLP
        concat_vector = tf.concat([gmf_vector, mlp_vector], axis=-1)
        
        # Output
        output = self.output_layer(concat_vector)
        
        return output
    
    def get_config(self):
        return {
            'num_users': self.num_users,
            'num_items': self.num_items,
            'embedding_dim': self.embedding_dim
        }
