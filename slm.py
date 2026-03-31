import os, requests, time

PROM_URL = os.getenv("PROMETHEUS_URL")
SLACK_URL = os.getenv("SLACK_WEBHOOK")

def send_slack(msg):
    requests.post(SLACK_URL, json={"text": msg})

def check_metrics():
    query = f'{PROM_URL}/api/v1/query?query=rate(http_requests_total{{status="500"}}[1m])'
    try:
        r = requests.get(query).json()
        print(f"Prometheus response: {r}")
        if r["data"]["result"]:
            send_slack("""RCA Detected: Downstream Service Failure
Root Service: service-b
Affected Service: service-a
Symptom: High HTTP 5xx rate observed
Suspected Cause: Backend service returning synthetic errors
Confidence: 0.86
Suggested Checks: Inspect service-b logs, check latency, verify health endpoint""")
    except Exception as e:
        print(f"Error querying Prometheus: {e}")

if __name__ == "__main__":
    print("SLM sidecar RCA loop started...")
    while True:
        check_metrics()
        time.sleep(10)

