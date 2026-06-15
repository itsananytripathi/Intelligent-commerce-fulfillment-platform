"""
XGBoost Conversion Prediction Model.
Predicts purchase probability based on customer behavior.
"""

import numpy as np
import xgboost as xgb
from typing import Dict, Any, Optional
import pickle
import os


class ConversionModel:
    """XGBoost model for conversion prediction."""
    
    def __init__(self, model_path: str = "models/conversion_xgboost.pkl"):
        self.model_path = model_path
        self.model = None
        self.feature_names = ["orders_count", "avg_order_value", "days_since_last_purchase"]
        self.load_model()
    
    def load_model(self) -> None:
        """Load the trained model from disk."""
        if os.path.exists(self.model_path):
            try:
                with open(self.model_path, "rb") as f:
                    self.model = pickle.load(f)
                print(f"Conversion model loaded from {self.model_path}")
            except Exception as e:
                print(f"Error loading conversion model: {e}")
                self.model = None
        else:
            print(f"Model file not found at {self.model_path}, will use fallback prediction")
            self.model = None
    
    def save_model(self) -> None:
        """Save the trained model to disk."""
        if self.model:
            os.makedirs(os.path.dirname(self.model_path), exist_ok=True)
            with open(self.model_path, "wb") as f:
                pickle.dump(self.model, f)
            print(f"Conversion model saved to {self.model_path}")
    
    def train(self, X_train: np.ndarray, y_train: np.ndarray) -> None:
        """Train the XGBoost model."""
        self.model = xgb.XGBClassifier(
            n_estimators=100,
            max_depth=6,
            learning_rate=0.1,
            objective="binary:logistic",
            random_state=42
        )
        self.model.fit(X_train, y_train)
        self.save_model()
    
    def predict(self, features: Dict[str, Any]) -> float:
        """
        Predict purchase probability.
        
        Args:
            features: Dictionary with keys:
                - orders_count: int
                - avg_order_value: float
                - days_since_last_purchase: int
        
        Returns:
            Purchase probability (0-1)
        """
        if self.model is None:
            # Fallback to rule-based prediction
            return self._fallback_prediction(features)
        
        # Extract features in correct order
        X = np.array([[
            features.get("orders_count", 0),
            features.get("avg_order_value", 0),
            features.get("days_since_last_purchase", 0)
        ]])
        
        # Predict probability
        probability = self.model.predict_proba(X)[0][1]
        return float(probability)
    
    def _fallback_prediction(self, features: Dict[str, Any]) -> float:
        """
        Rule-based fallback prediction when model is not available.
        """
        orders_count = features.get("orders_count", 0)
        avg_order_value = features.get("avg_order_value", 0)
        days_since_last = features.get("days_since_last_purchase", 365)
        
        # Simple heuristic
        base_score = 0.5
        
        # More orders = higher probability
        orders_factor = min(orders_count / 20, 0.3)
        
        # Higher order value = higher probability
        value_factor = min(avg_order_value / 5000, 0.2)
        
        # Recent purchase = higher probability
        recency_factor = max(0, 1 - days_since_last / 90) * 0.3
        
        probability = base_score + orders_factor + value_factor + recency_factor
        return min(max(probability, 0), 1)


# Global model instance
conversion_model = ConversionModel()


def get_conversion_model() -> ConversionModel:
    """Get the global conversion model instance."""
    return conversion_model


if __name__ == "__main__":
    # Test the model
    test_features = {
        "orders_count": 12,
        "avg_order_value": 3500,
        "days_since_last_purchase": 15
    }
    
    model = get_conversion_model()
    probability = model.predict(test_features)
    print(f"Purchase probability: {probability:.2f}")
