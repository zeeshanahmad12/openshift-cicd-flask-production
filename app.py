from flask import Flask, jsonify
app = Flask(__name__)

@app.route('/')
def hello():
    # Aap isay baad mein "GREEN" kar ke version 2 test kar sakte hain
    return "<h1>Version 1: My App is BLUE </h1><p>Status: Production Ready with Probes</p>"

@app.route('/health')
def health_check():
    # Ye route OpenShift ke Liveness/Readiness probes ke liye hai
    return jsonify(status="UP"), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
