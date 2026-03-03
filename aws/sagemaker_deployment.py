import boto3
import sagemaker
from sagemaker.tensorflow import TensorFlowModel
from sagemaker.predictor import Predictor

class RecommenderDeployment:
    """Deploy recommendation model ke AWS SageMaker"""
    
    def __init__(self, role_arn, region='us-east-1'):
        self.role = role_arn
        self.region = region
        self.sagemaker_session = sagemaker.Session()
        self.s3_client = boto3.client('s3', region_name=region)
    
    def upload_model_to_s3(self, local_model_path, bucket_name, s3_key):
        """Upload trained model ke S3"""
        print(f"Uploading model to s3://{bucket_name}/{s3_key}")
        self.s3_client.upload_file(local_model_path, bucket_name, s3_key)
        return f"s3://{bucket_name}/{s3_key}"
    
    def deploy_tensorflow_model(self, model_s3_uri, instance_type='ml.m5.xlarge'):
        """Deploy TensorFlow model ke SageMaker endpoint"""
        
        # Create TensorFlow model
        tensorflow_model = TensorFlowModel(
            model_data=model_s3_uri,
            role=self.role,
            framework_version='2.11',
            sagemaker_session=self.sagemaker_session
        )
        
        # Deploy to endpoint
        predictor = tensorflow_model.deploy(
            initial_instance_count=1,
            instance_type=instance_type,
            endpoint_name='recsys-ncf-endpoint'
        )
        
        print(f"Model deployed to endpoint: {predictor.endpoint_name}")
        return predictor
    
    def get_recommendations(self, endpoint_name, user_id, num_items, top_k=10):
        """Get recommendations from deployed endpoint"""
        
        runtime = boto3.client('sagemaker-runtime', region_name=self.region)
        
        # Prepare input
        import json
        import numpy as np
        
        user_array = np.full(num_items, user_id).tolist()
        item_array = list(range(num_items))
        
        payload = {
            'instances': [
                {'user_input': user_array, 'item_input': item_array}
            ]
        }
        
        # Invoke endpoint
        response = runtime.invoke_endpoint(
            EndpointName=endpoint_name,
            ContentType='application/json',
            Body=json.dumps(payload)
        )
        
        # Parse response
        result = json.loads(response['Body'].read().decode())
        predictions = result['predictions'][0]
        
        # Get top-k
        top_indices = np.argsort(predictions)[-top_k:][::-1]
        
        return top_indices, [predictions[i] for i in top_indices]
    
    def create_lambda_function(self, function_name, endpoint_name):
        """Create Lambda function untuk serverless inference"""
        
        lambda_code = f"""
import json
import boto3

runtime = boto3.client('sagemaker-runtime')

def lambda_handler(event, context):
    user_id = event['user_id']
    top_k = event.get('top_k', 10)
    
    # Invoke SageMaker endpoint
    response = runtime.invoke_endpoint(
        EndpointName='{endpoint_name}',
        ContentType='application/json',
        Body=json.dumps({{'user_id': user_id, 'top_k': top_k}})
    )
    
    result = json.loads(response['Body'].read().decode())
    
    return {{
        'statusCode': 200,
        'body': json.dumps(result)
    }}
"""
        
        return lambda_code

# Example usage
if __name__ == "__main__":
    # Configuration
    ROLE_ARN = "arn:aws:iam::ACCOUNT_ID:role/SageMakerRole"
    BUCKET_NAME = "my-recsys-models"
    
    # Initialize deployment
    deployer = RecommenderDeployment(role_arn=ROLE_ARN)
    
    # Upload model
    model_uri = deployer.upload_model_to_s3(
        local_model_path="models/ncf_model.tar.gz",
        bucket_name=BUCKET_NAME,
        s3_key="models/ncf/model.tar.gz"
    )
    
    # Deploy
    predictor = deployer.deploy_tensorflow_model(model_uri)
    
    # Test inference
    recommendations, scores = deployer.get_recommendations(
        endpoint_name='recsys-ncf-endpoint',
        user_id=123,
        num_items=1000,
        top_k=10
    )
    
    print("Recommendations:", recommendations)
    print("Scores:", scores)
