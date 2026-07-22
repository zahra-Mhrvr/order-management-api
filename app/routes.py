from flask import Blueprint, jsonify


main = Blueprint(
    "main",
    __name__
)


@main.route("/health", methods=["GET"])
def health_check():

    return jsonify(
        {
            "status": "running"
        }
    )

@main.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Order Management API"})


@main.route("/info", methods=["GET"])
def api_info():
    return jsonify(
        {
            "name": "Order Management API",
            "version": "1.0",
            "status": "running"
        }
    )

@main.route("/orders/<int:order_id>", methods=["GET"])
def get_order(order_id):
    return jsonify(
        {
            "order_id": order_id,
            "status": "processing"
        }
    )