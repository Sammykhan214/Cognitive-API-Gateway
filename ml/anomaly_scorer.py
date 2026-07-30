# Z-score logic

import math
from redis.client import redis_client

class AnomalyScorer:
    def __init__(self, redis_client):
        self.redis_client = redis_client
        self.z_threshold = 2.5  # Z-score threshold for anomaly detection

    def score(self, user_id: str, features: dict) -> float:
        # Fetch historical mean/std for this user from Redis (Populated by AdaptiveTuner)

        mean = float(self.redis.hget(f"stats:{user_id}", "mean") or 100.0)
        std = float(self.redis.hget(f"stats:{user_id}", "std") or 50.0)

        # Simple score: how much does payload_size deviate?
        payload = features.get("payload_size", 0)
        if std == 0:
            return 0.
        z = (payload - mean) / std if std != 0 else 0
        return abs(z)

    def should_penalize(self, user_id:str, features:dict) -> bool:
        return self.score(user_id, features) > self.z_threshold

