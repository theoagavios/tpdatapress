from flask import Flask, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
# CORS permet au Front de discuter avec l'API même s'ils ne sont pas sur le même port (très utile en dev)
CORS(app)

@app.route('/')
def home():
    # Consigne : Endpoint / retournant un JSON simple
    return jsonify({
        "service": "DataPress API",
        "version": "1.0",
        "message": "Bienvenue sur l'API du POC"
    })

@app.route('/health')
def health():
    # Consigne : Endpoint /health pour indiquer l'état
    return jsonify({
        "status": "up",
        "checks": "Tout va bien"
    })

if __name__ == '__main__':
    # L'application écoutera sur le port 5000
    app.run(host='0.0.0.0', port=5000)