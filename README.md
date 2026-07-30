# 🧠 Cognitive API Gateway

A production-grade distributed API Gateway with **pluggable rate limiting** (Fixed Window, Sliding Window, Token Bucket, Leaky Bucket) enhanced with **ML/LLM intelligence**:

- **Anomaly Detection**: Z-score based silent abuser penalization.
- **Adaptive Tuning**: Auto-adjusts limits based on traffic patterns.
- **LLM Policy Engine**: Configure throttling via natural language.

## Quick Start

1. Copy `.env.example` to `.env` and add your OpenAI key.
2. Run `docker-compose up --build`
3. Visit `http://localhost:8000/health`
