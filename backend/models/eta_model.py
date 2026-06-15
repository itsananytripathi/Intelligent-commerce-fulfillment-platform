"""
LightGBM ETA Prediction Model.
Predicts estimated time of arrival based on route conditions.
"""

import numpy as np
import lightgbm as lgb
from typing import Dict, Any, Optional
import pickle
import os


class ETAModel:
    """LightGBM model for ETA prediction."""
    
    def __init__(self, model_path: str = "models/eta_lightgbm.pkl"):
        self.model_path = model_path
        self.model = None
        self.feature_names = ["distance", "traffic_low", "traffic_medium", "traffic_high", 
                             "weather_clear", "weather_cloudy", "weather_rain", "weather_snow"]
        self.load_model()
    
    def load_model(self) -> None:
        """Load the trained model from disk."""
        if os.path.exists(self.model_path):
            try:
                with open(self.model_path, "rb") as f:
                    self.model = pickle.load(f)
                print(f"ETA model loaded from {self.model_path}")
            except Exception as e:
                print(f"Error loading ETA model: {e}")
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
            print(f"ETA model saved to {self.model_path}")
    
    def train(self, X_train: np.ndarray, y_train: np.ndarray) -> None:
        """Train the LightGBM model."""
        self.model = lgb.LGBMRegressor(
            n_estimators=100,
            max_depth=6,
            learning_rate=0.1,
            random_state=42,
            verbose=-1
        )
        self.model.fit(X_train, y_train)
        self.save_model()
    
    def _encode_features(self, features: Dict[str, Any]) -> np.ndarray:
        """
        Encode categorical features for model input.
        
        Args:
            features: Dictionary with keys:
                - distance: float (km)
                - traffic: str (low, medium, high)
                - weather: str (clear, cloudy, rain, snow)
        
        Returns:
            Encoded feature array
        """
        traffic = features.get("traffic", "medium")
        weather = features.get("weather", "clear")
        
        # One-hot encode traffic
        traffic_low = 1 if traffic == "low" else 0
        traffic_medium = 1 if traffic == "medium" else 0
        traffic_high = 1 if traffic == "high" else 0
        
        # One-hot encode weather
        weather_clear = 1 if weather == "clear" else 0
        weather_cloudy = 1 if weather == "cloudy" else 0
        weather_rain = 1 if weather == "rain" else 0
        weather_snow = 1 if weather == "snow" else 0
        
        return np.array([[
            features.get("distance", 0),
            traffic_low,
            traffic_medium,
            traffic_high,
            weather_clear,
            weather_cloudy,
            weather_rain,
            weather_snow
        ]])
    
    def predict(self, features: Dict[str, Any]) -> float:
        """
        Predict ETA in hours.
        
        Args:
            features: Dictionary with keys:
                - distance: float (km)
                - traffic: str (low, medium, high)
                - weather: str (clear, cloudy, rain, snow)
        
        Returns:
            ETA in hours
        """
        if self.model is None:
            # Fallback to rule-based prediction
            return self._fallback_prediction(features)
        
        # Encode features
        X = self._encode_features(features)
        
        # Predict ETA
        eta = self.model.predict(X)[0]
        return float(eta)
    
    def _fallback_prediction(self, features: Dict[str, Any]) -> float:
        """
        Rule-based fallback prediction when model is not available.
        """
        distance = features.get("distance", 0)
        traffic = features.get("traffic", "medium")
        weather = features.get("weather", "clear")
        
        # Base speed: 60 km/h
        base_speed = 60
        
        # Traffic impact
        traffic_multiplier = {
            "low": 1.2,
            "medium": 1.0,
            "high": 0.7
        }.get(traffic, 1.0)
        
        # Weather impact
        weather_multiplier = {
            "clear": 1.0,
            "cloudy": 0.95,
            "rain": 0.8,
            "snow": 0.6
        }.get(weather, 1.0)
        
        # Calculate ETA
        effective_speed = base_speed * traffic_multiplier * weather_multiplier
        eta = distance / effective_speed if effective_speed > 0 else 0
        
        return eta


# Global model instance
eta_model = ETAModel()


def get_eta_model() -> ETAModel:
    """Get the global ETA model instance."""
    return eta_model


if __name__ == "__main__":
    # Test the model
    test_features = {
        "distance": 220,
        "traffic": "medium",
        "weather": "clear"
    }
    
    model = get_eta_model()
    eta = model.predict(test_features)
    print(f"ETA: {eta:.2f} hours")
