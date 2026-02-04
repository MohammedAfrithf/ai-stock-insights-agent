from flask import Flask, request, jsonify
from flask_cors import CORS

from agent import run_agent

app = Flask(__name__)
CORS(app)


@app.route("/analyze", methods=["POST"])
def analyze_stock():
    data = request.json

    stock = data.get("stock")
    question = data.get("question")

    if not stock or not question:
        return jsonify({"error": "Missing stock or question"}), 400

    query = f"Analyze {stock}. {question}"

    result = run_agent(query)
    return jsonify({
        "response": result
    })


if __name__ == "__main__":
    app.run(debug=True)
