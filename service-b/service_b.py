from flask import Flask, Response
import random, time, os, logging
from prometheus_client import Counter, Histogram, generate_latest

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

FAIL_MODE = os.getenv("FAIL_MODE", "none")

# Prometheus metrics
REQUEST_COUNT = Counter('service_b_request_count', 'Total requests handled by Service B')
ERROR_COUNT = Counter('service_b_error_count', 'Total errors returned by Service B')
LATENCY = Histogram('service_b_request_latency_seconds', 'Latency of Service B requests in seconds')

@app.route("/process", methods=["GET"])
def process():
    REQUEST_COUNT.inc()
    start = time.time()
    try:
        if FAIL_MODE == "5xx" and random.random() < 0.5:
            ERROR_COUNT.inc()
            return "Synthetic failure", 500
        elif FAIL_MODE == "slow":
            time.sleep(2)
        elif FAIL_MODE == "timeout":
            time.sleep(10)
        latency = time.time() - start
        LATENCY.observe(latency)
        logging.info(f"Service B latency={latency:.2f}s status=200")
        return "Success", 200
    except Exception as e:
        ERROR_COUNT.inc()
        logging.error(f"Error in Service B: {e}")
        return {"error": str(e)}, 500

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype="text/plain")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)

