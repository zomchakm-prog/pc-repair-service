from flask import Flask, jsonify, request

from src.database import initialize_database
from src.repair_service import create_repair_request


app = Flask(__name__)

initialize_database()


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/repair-requests", methods=["POST"])
def submit_repair_request():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Очікується JSON із даними заявки."}), 400

    customer_id = data.get("customer_id")
    computer_id = data.get("computer_id")
    description = data.get("description")

    if not isinstance(customer_id, int) or isinstance(customer_id, bool):
        return jsonify({"error": "Некоректний ID клієнта."}), 400

    if not isinstance(computer_id, int) or isinstance(computer_id, bool):
        return jsonify({"error": "Некоректний ID комп'ютера."}), 400

    try:
        repair_request = create_repair_request(
            customer_id,
            computer_id,
            description
        )
        return jsonify(repair_request), 201

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


if __name__ == "__main__":
    app.run(debug=True)