from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

data_store = []

@app.route("/data")
def get_data():
    return jsonify(data_store[-50:])

def add_data(value, anomaly=False):
    data_store.append({
        "value": value,
        "anomaly": anomaly
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)