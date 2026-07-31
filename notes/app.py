from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Notes Service</h1>
    <p>Three Service Kubernetes Project</p>
    <p>Service 2: Notes</p>
    <p>Running on Port 8000</p>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)