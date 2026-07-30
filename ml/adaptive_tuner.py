import time
import statistics
import threading
from redis.client import redis_client

class AdaptiveTuner:
    def __init__(self, redis_client):
        self.redis = redis_client
        self.running = True

    def start_background_task(self):
        def update_stats():
            while self.running:
                # In production: Fetch last 100 payload sizes from Redis list
                # For Day 1: Just a stub that sleeps
                # Example: self.redis.lrange("payloads:user123", 0, -1)
                time.sleep(60)  # Run every minute
                print("[AdaptiveTuner] Stats updated (stub)")

        thread = threading.Thread(target=update_stats, daemon=True)
        thread.start()
        print("[AdaptiveTuner] Background thread started.")

    def stop(self):
        self.running = False

        