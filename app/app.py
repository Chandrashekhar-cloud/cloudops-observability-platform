from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics
from prometheus_client import Counter, Gauge
import random
import time

app = Flask(__name__)

# Prometheus Flask Exporter
# Automatically exposes /metrics
metrics = PrometheusMetrics(app)

# Custom Prometheus Metrics
REQUESTS = Counter(
    "app_requests_total",
    "Total API requests"
)

ACTIVE_USERS = Gauge(
    "app_active_users",
    "Current active users"
)


# Home Endpoint
@app.route("/")
def home():
    REQUESTS.inc()
    ACTIVE_USERS.set(random.randint(10, 100))

    return jsonify({
        "project": "CloudOps Observability Platform",
        "status": "running"
    })


# Orders API Endpoint
@app.route("/api/orders")
def orders():
    REQUESTS.inc()

    return jsonify({
        "orders": random.randint(100, 1000),
        "timestamp": time.time()
    })


# Health Check Endpoint
@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })


# Failure Testing: Simulate High Latency
@app.route("/slow")
def slow():
    time.sleep(1)

    return {
        "status": "slow response"
    }


# Failure Testing: Simulate HTTP 500 Error
@app.route("/error")
def error():
    return {
        "status": "internal error"
    }, 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
