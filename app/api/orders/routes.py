from flask import Blueprint, jsonify


orders_bp = Blueprint(
    "orders",
    __name__
)


@orders_bp.route(
    "/orders",
    methods=["POST"]
)
def create_order():

    return jsonify(
        {
            "message": "Order created"
        }
    ), 201



@orders_bp.route(
    "/orders/<int:order_id>",
    methods=["GET"]
)
def get_order(order_id):

    return jsonify(
        {
            "order_id": order_id
        }
    )