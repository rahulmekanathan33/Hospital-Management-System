from flask import Flask, render_template, jsonify, request
import requests

app = Flask(__name__)
API_URL = "http://127.0.0.1:5001/api"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/<path:endpoint>', methods=['GET', 'POST', 'DELETE'])
def api_proxy(endpoint):
    url = f"{API_URL}/{endpoint}"
    if request.method == 'GET':
        response = requests.get(url)
    elif request.method == 'POST':
        response = requests.post(url, json=request.json)
    elif request.method == 'DELETE':
        response = requests.delete(url)
    return jsonify(response.json())

if __name__ == '__main__':
    app.run(debug=True, port=5000)
