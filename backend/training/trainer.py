import tensorflow as tf
import numpy as np
from typing import Dict, Tuple
import time

class RecommenderTrainer:
    """Training pipeline untuk recommendation models"""
    
    def __init__(self, model, optimizer='adam', loss='binary_crossentropy'):
        self.model = model
        self.optimizer = tf.keras.optimizers.get(optimizer)
        self.loss_fn = tf.keras.losses.get(loss)
        
        # Metrics
        self.train_loss = tf.keras.metrics.Mean(name='train_loss')
        self.val_loss = tf.keras.metrics.Mean(name='val_loss')
    
    @tf.function
    def train_step(self, x, y):
        """Single training step"""
        with tf.GradientTape() as tape:
            predictions = self.model(x, training=True)
            loss = self.loss_fn(y, predictions)
            
            # Add model losses (e.g., KL divergence for VAE)
            if self.model.losses:
                loss += tf.add_n(self.model.losses)
        
        gradients = tape.gradient(loss, self.model.trainable_variables)
        self.optimizer.apply_gradients(zip(gradients, self.model.trainable_variables))
        
        self.train_loss.update_state(loss)
        return loss
    
    @tf.function
    def val_step(self, x, y):
        """Single validation step"""
        predictions = self.model(x, training=False)
        loss = self.loss_fn(y, predictions)
        
        self.val_loss.update_state(loss)
        return loss
    
    def train(self, train_dataset, val_dataset, epochs=10, callbacks=None):
        """Full training loop"""
        history = {
            'train_loss': [],
            'val_loss': [],
            'epoch_time': []
        }
        
        for epoch in range(epochs):
            start_time = time.time()
            
            # Reset metrics
            self.train_loss.reset_states()
            self.val_loss.reset_states()
            
            # Training
            for x_batch, y_batch in train_dataset:
                self.train_step(x_batch, y_batch)
            
            # Validation
            for x_batch, y_batch in val_dataset:
                self.val_step(x_batch, y_batch)
            
            epoch_time = time.time() - start_time
            
            # Record metrics
            history['train_loss'].append(float(self.train_loss.result()))
            history['val_loss'].append(float(self.val_loss.result()))
            history['epoch_time'].append(epoch_time)
            
            print(f'Epoch {epoch + 1}/{epochs}')
            print(f'Train Loss: {self.train_loss.result():.4f}')
            print(f'Val Loss: {self.val_loss.result():.4f}')
            print(f'Time: {epoch_time:.2f}s\n')
            
            # Callbacks
            if callbacks:
                for callback in callbacks:
                    callback(epoch, history)
        
        return history
    
    def evaluate_ranking(self, test_data, k=10):
        """Evaluate ranking metrics"""
        precision_at_k = []
        recall_at_k = []
        ndcg_at_k = []
        
        for user_items, true_items in test_data:
            predictions = self.model(user_items, training=False)
            top_k_indices = tf.argsort(predictions, direction='DESCENDING')[:k]
            
            # Calculate metrics
            hits = len(set(top_k_indices.numpy()) & set(true_items))
            precision_at_k.append(hits / k)
            recall_at_k.append(hits / len(true_items) if len(true_items) > 0 else 0)
        
        return {
            'precision@k': np.mean(precision_at_k),
            'recall@k': np.mean(recall_at_k),
            'ndcg@k': np.mean(ndcg_at_k) if ndcg_at_k else 0.0
        }
