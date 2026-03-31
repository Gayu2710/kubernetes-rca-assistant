import requests
from flask import Flask

app = Flask(__name__)

@app.route("/")
def root():
    try:
        # Forward request to Service B
        r = requests.get("http://service-b:5000/fail")
        return f"Service B responded with {r.status_code}"
    except Exception as e:
        return f"Error contacting Service B: {e}", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

