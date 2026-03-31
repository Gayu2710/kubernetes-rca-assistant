from flask import Flask
import time

app = Flask(__name__)

@app.route("/")  
def healthy():
    return "Hello from Service B", 200

@app.route("/fail")
def fail():
    return "Internal Server Error", 500

@app.route("/slow")
def slow():
    time.sleep(5)
    return "This took 5 seconds", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

