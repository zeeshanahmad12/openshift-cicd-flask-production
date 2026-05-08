from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return """
    <body style='background-color: #2e6da4; color: white; text-align: center; padding-top: 50px; font-family: sans-serif;'>
        <h1>Version 1: My App is BLUE </h1>
        <p>Status: Production Ready | Pod: {pod}</p>
    </body>
    """.format(pod=os.getenv('HOSTNAME', 'Unknown'))

@app.route('/health')
def health():
    return "OK", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
