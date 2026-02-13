#!/usr/bin/env python
"""Main application entry point"""

import os
from dotenv import load_dotenv
from app import create_app, db
from ml_model import BPPredictionModel
from logger_config import logger

# Load environment variables
load_dotenv()

# Create Flask app
app = create_app(os.getenv('FLASK_ENV', 'development'))

# Train ML model on startup
with app.app_context():
    try:
        logger.info("Initializing ML Model...")
        model = BPPredictionModel()
        
        # Try to train if packages are available
        try:
            from ml_model import SKLEARN_AVAILABLE
            if SKLEARN_AVAILABLE:
                # Create synthetic data and train
                df = model.create_synthetic_data(1000)
                
                if df is not None:
                    feature_cols = ['age', 'weight', 'height', 'heart_rate', 'sodium_intake', 
                                   'physical_activity', 'stress_level', 'alcohol_consumption', 
                                   'sleep_hours', 'water_intake']
                    model.feature_names = feature_cols
                    
                    X = df[feature_cols]
                    y = df['bp_category']
                    
                    metrics = model.train_model(X, y)
                    logger.info(f"Model trained with accuracy: {metrics.get('accuracy', 'N/A')}")
                else:
                    logger.info("Using fallback prediction mode")
            else:
                logger.info("ML packages not available - using fallback prediction mode")
        except Exception as e:
            logger.warning(f"Could not train ML model: {str(e)} - Using fallback mode")
        
    except Exception as e:
        logger.error(f"Error during model initialization: {str(e)}")

if __name__ == '__main__':
    logger.info("Starting PulseGuard AI Application")
    logger.info(f"Running on http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
