import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

class WideAndDeep(keras.Model):
    """
    Wide & Deep Learning Model
    
    Kombinasi:
    1. Wide: Linear model untuk memorization
    2. Deep: DNN untuk generalization
    """
    
    def __init__(self, num_users, num_items, embedding_dim=32, deep_layers=[128, 64, 32]):
        super(WideAndDeep, self).__init__()
        
        # Wide component - Linear model
        self.wide_user = layers.Embedding(num_users, 1, name='wide_user')
        self.wide_item = layers.Embedding(num_items, 1, name='wide_item')
        
        # Deep component - Embeddings
        self.deep_user_embedding = layers.Embedding(
            num_users, embedding_dim, name='deep_user_embedding'
        )
        self.deep_item_embedding = layers.Embedding(
            num_items, embedding_dim, name='deep_item_embedding'
        )
        
        # Deep component - MLP
        self.deep_layers = []
        for units in deep_layers:
            self.deep_layers.append(layers.Dense(units, activation='relu'))
            self.deep_layers.append(layers.BatchNormalization())
            self.deep_layers.append(layers.Dropout(0.3))
        
        # Output layer
        self.output_layer = layers.Dense(1, activation='sigmoid')
    
    def call(self, inputs, training=False):
        user_input, item_input = inputs
        
        # Wide path
        wide_user_vec = self.wide_user(user_input)
        wide_item_vec = self.wide_item(item_input)
        wide_output = wide_user_vec + wide_item_vec
        
        # Deep path
        deep_user_vec = self.deep_user_embedding(user_input)
        deep_item_vec = self.deep_item_embedding(item_input)
        deep_concat = tf.concat([deep_user_vec, deep_item_vec], axis=-1)
        
        deep_output = deep_concat
        for layer in self.deep_layers:
            if isinstance(layer, layers.Dropout) or isinstance(layer, layers.BatchNormalization):
                deep_output = layer(deep_output, training=training)
            else:
                deep_output = layer(deep_output)
        
        # Combine wide and deep
        combined = tf.concat([wide_output, deep_output], axis=-1)
        output = self.output_layer(combined)
        
        return output
