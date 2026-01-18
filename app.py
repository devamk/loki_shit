from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

# Load pickle object at startup
with open("sample_predict_function.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/", methods=["GET"])
def health():
    return "health", 200


@app.route("/predict", methods=["POST"])
def predict_route():
    data = request.get_json()

    if not data or "input" not in data:
        return jsonify({"error": "Missing 'input' field"}), 400

    input_text = data["input"]

    try:
        output = model(input_text)
        return jsonify({"output": output})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# IMPORTANT: no app.run() for Render
