# The FastAPI entry point - initializes ML stubs
from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
import time

from config.settings import settings
from redis.client import redis_client
from ml.feature_extractor import RequestFeatureExtractor
from ml.anomaly_scorer import AnomalyScorer
from ml.adaptive_tuner import AdaptiveTuner

app = FastAPI(title="Cognitive API Gateway", version="0.1.0")

# Initialize ML components
feature_extractor = RequestFeatureExtractor()
anomaly_scorer = AnomalyScorer(redis_client)
adaptive_tuner = AdaptiveTuner(redis_client)

#Start the backgorund adaptive tuner head
adaptive_tuner.start_background_task()

# Health & Readiness Probes
@app.get("/health")
async def health():
    return {
        "status": "ok",
        "service": "cognitive-gateway",
        "ml_adaptive": "running",
        "anomaly_detection": "active"
    }

@app.get("/ready")
async def ready():
    # Check if Redis is available
    try:
        redis_client.ping()
        return {"status": "ready"}
    except Exception as e:
        return JSONResponse(status_code=503, content={"status": "unavailable"})

# --- Core Gateway Middleware ---
@app.middleware("http")
async def gateway_middleware(request: Request, call_next):
    start_time = time.time()

    # 1. Extract features from the request
    features = feature_extractor.extract(request)

    # 2. Placeholder for Anomaly Scoring (Will be wired on Day 8)
    # user_id = request.headers.get("X-User-ID", request.client.host)
    # score = anomaly_scorer.score(user_id, features)

    # 3. Process request (Proxying logic will come on Day 3)
    response = await call_next(request)

    # 4. Add custom headers (Placeholder for Retry-After later)
    response.headers["X-Gateway_Version"] = "0.1.0"
    return response

# --- Root ---
@app.get("/")
async def root():
    return {
        "message": "Welcome to the Cognitive API Gateway",
        "version": "0.1.0",
        "endpoints": {
            "/health": "Health check endpoint",
            "/ready": "Readiness check endpoint",
            "/admin/llm-policy": "LLM policy management endpoint (POST)"
        }
    }