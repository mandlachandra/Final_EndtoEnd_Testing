# Great question 🙌 — this is a real-world testing scenario (and interviewers love to ask it). In frameworks like Pytest (used for Michaels automation), you can chain test cases so that the output of one test becomes input for another using fixtures or yield.
#
# Let me explain with an example from Michaels E-commerce flow 👇
#
# 🔹 Scenario
#
# Login Test → logs into Michaels website and returns a session/user token.
#
# Add to Cart Test → needs the session from login to add product to cart.
#
# Checkout Test → needs the cart ID from "Add to Cart" to proceed with checkout.
#
# So here, each test’s output is the next test’s input.
#
# 🔹 Implementation in Pytest (Chaining with Fixtures)
# import pytest
#
# # ---------- FIXTURES ----------
#
# @pytest.fixture(scope="session")
# def login_user():
#     # Simulate login and return session/user_id
#     user_session = {"username": "test_user", "token": "abc123"}
#     print("Login successful. Session token:", user_session["token"])
#     return user_session
#
#
# @pytest.fixture(scope="session")
# def add_to_cart(login_user):
#     # Use login_user fixture output
#     session = login_user
#     product_id = "P12345"
#     cart = {"cart_id": "CART789", "product": product_id, "user": session["username"]}
#     print(f"Product {product_id} added to cart {cart['cart_id']} for user {session['username']}")
#     return cart
#
#
# @pytest.fixture(scope="session")
# def checkout(add_to_cart):
#     # Use add_to_cart fixture output
#     cart = add_to_cart
#     order = {"order_id": "ORDER456", "cart_id": cart["cart_id"], "status": "confirmed"}
#     print(f"Checkout complete. Order ID: {order['order_id']}")
#     return order
#
#
# # ---------- TEST CASES ----------
#
# def test_login(login_user):
#     assert login_user["token"] == "abc123"   # validate login success
#
#
# def test_add_to_cart(add_to_cart):
#     assert add_to_cart["cart_id"] == "CART789"   # validate cart created
#
#
# def test_checkout(checkout):
#     assert checkout["status"] == "confirmed"   # validate checkout success
#
# 🔹 How it Works
#
# login_user runs first → returns session token.
#
# add_to_cart depends on login_user → takes session and creates cart.
#
# checkout depends on add_to_cart → uses cart to place order.
#
# Pytest manages dependencies automatically via fixtures.
#
# 🔹 Execution Command
# pytest -v -s test_michaels_flow.py
#
#
# Output will show:
#
# Login successful. Session token: abc123
# Product P12345 added to cart CART789 for user test_user
# Checkout complete. Order ID: ORDER456
#
#
# ✅ Interview-ready explanation:
#
# “In Michaels automation, when one test’s output is the input of another
# (e.g., login → cart → checkout), I use Pytest fixtures. Each fixture returns a value
# (like session, cart_id, order_id) that downstream tests consume. This way, tests remain independent but still
# pass data in a controlled chain. It’s cleaner than using global variables.”