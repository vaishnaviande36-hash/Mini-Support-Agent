from csv_agent import get_order
from rag import ask_rag
import re


def route_query(question):

    # 1. Check if router is called
    print("ROUTER CALLED")
    print("Question:", question)

    # Find order IDs like ORD1001
    match = re.search(r"ORD\d+", question.upper())

    if match:
        order_id = match.group()

        # 2. Print detected order ID
        print("Detected Order ID:", order_id)

        order = get_order(order_id)

        if order is None:
            return f"Order {order_id} not found."

        return f"""
Order ID: {order['order_id']}
Customer: {order['customer_name']}
Product: {order['product']}
Status: {order['status']}
Amount: ₹{order['amount_inr']}
Payment: {order['payment_method']}
"""

    # 3. If no order ID found, RAG will be used
    print("Using RAG")

    return ask_rag(question)