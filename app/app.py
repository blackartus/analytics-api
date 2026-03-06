from flask import Flask, jsonify, request


app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/data", methods=["POST"])
def add_data():
    json_data = request.get_json()
    # Tutaj w praktyce zapis do bazy
    return {"received": json_data}, 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
