import pandas as pd
import numpy as np
from typing import Tuple
import tensorflow as tf

class MovieLensLoader:
    """Load dan preprocess MovieLens dataset"""
    
    def __init__(self, data_path='data/ml-25m'):
        self.data_path = data_path
        self.ratings = None
        self.num_users = 0
        self.num_items = 0
    
    def load_data(self):
        """Load MovieLens ratings"""
        self.ratings = pd.read_csv(
            f'{self.data_path}/ratings.csv',
            usecols=['userId', 'movieId', 'rating', 'timestamp']
        )
        
        # Create user and item mappings
        self.user_ids = self.ratings['userId'].unique()
        self.item_ids = self.ratings['movieId'].unique()
        
        self.num_users = len(self.user_ids)
        self.num_items = len(self.item_ids)
        
        # Create mappings
        self.user_map = {id: idx for idx, id in enumerate(self.user_ids)}
        self.item_map = {id: idx for idx, id in enumerate(self.item_ids)}
        
        # Map to indices
        self.ratings['user_idx'] = self.ratings['userId'].map(self.user_map)
        self.ratings['item_idx'] = self.ratings['movieId'].map(self.item_map)
        
        return self.ratings
    
    def create_implicit_feedback(self, threshold=4.0):
        """Convert ratings to implicit feedback (binary)"""
        self.ratings['implicit'] = (self.ratings['rating'] >= threshold).astype(int)
        return self.ratings
    
    def train_test_split(self, test_size=0.2, random_state=42):
        """Split data into train and test"""
        from sklearn.model_selection import train_test_split
        
        train_df, test_df = train_test_split(
            self.ratings,
            test_size=test_size,
            random_state=random_state,
            stratify=self.ratings['user_idx']
        )
        
        return train_df, test_df
    
    def create_tf_dataset(self, df, batch_size=256, shuffle=True):
        """Create TensorFlow dataset"""
        users = df['user_idx'].values
        items = df['item_idx'].values
        labels = df['implicit'].values
        
        dataset = tf.data.Dataset.from_tensor_slices((
            (users, items),
            labels
        ))
        
        if shuffle:
            dataset = dataset.shuffle(buffer_size=10000)
        
        dataset = dataset.batch(batch_size).prefetch(tf.data.AUTOTUNE)
        
        return dataset
    
    def create_user_item_matrix(self):
        """Create sparse user-item interaction matrix"""
        from scipy.sparse import csr_matrix
        
        matrix = csr_matrix(
            (self.ratings['implicit'].values,
             (self.ratings['user_idx'].values, self.ratings['item_idx'].values)),
            shape=(self.num_users, self.num_items)
        )
        
        return matrix
