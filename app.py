from flask import Flask, render_template, jsonify
import os
import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", 
                         timestamp=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                         version="1.0.0")

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.datetime.now().isoformat(),
        "version": "1.0.0"
    })

@app.route("/api/info")
def info():
    return jsonify({
        "app": "Flask CI/CD Demo",
        "version": "1.0.0",
        "python_version": os.sys.version,
        "container": os.environ.get("HOSTNAME", "localhost")
    })

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)

