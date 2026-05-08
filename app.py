from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return """
    <body style='background-color: #28a745; color: white; text-align: center; padding-top: 50px; font-family: sans-serif;'>
        <h1> Automation Success!</h1>
        <p style='font-size: 24px;'>Version: <b>Green (V2)</b></p>
        <p>Managed by OpenShift Triggers</p>
        <hr style='width: 50%;'>
        <p>Pod Name: {pod}</p>
    </body>
    """.format(pod=os.getenv('HOSTNAME', 'Unknown'))

@app.route('/health')
def health():
    return "OK", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
