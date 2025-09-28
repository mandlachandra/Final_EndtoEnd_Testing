# This is exactly what happens in real projects (login → create resource → update resource → delete resource).
#
# Let’s take an E-commerce (Michaels-like) API flow 👇
#
# 🔹 Scenario (API Chaining)
#
# Login API → gets auth_token.
#
# Add to Cart API → needs auth_token, returns cart_id.
#
# Checkout API → needs cart_id, returns order_id.
#
# 🔹 Example in Pytest + Requests
# import pytest
# import requests
#
# BASE_URL = "https://api.michaels.com"
#
# # ---------- FIXTURES ----------
#
# @pytest.fixture(scope="session")
# def login_user():
#     url = f"{BASE_URL}/login"
#     payload = {"username": "test_user", "password": "Password123"}
#     response = requests.post(url, json=payload)
#     assert response.status_code == 200
#     token = response.json().get("token")
#     print("\nLogin Token:", token)
#     return token
#
#
# @pytest.fixture(scope="session")
# def add_to_cart(login_user):
#     url = f"{BASE_URL}/cart/add"
#     headers = {"Authorization": f"Bearer {login_user}"}
#     payload = {"product_id": "P12345", "quantity": 2}
#     response = requests.post(url, headers=headers, json=payload)
#     assert response.status_code == 201
#     cart_id = response.json().get("cart_id")
#     print("Cart ID:", cart_id)
#     return cart_id
#
#
# @pytest.fixture(scope="session")
# def checkout(add_to_cart, login_user):
#     url = f"{BASE_URL}/checkout"
#     headers = {"Authorization": f"Bearer {login_user}"}
#     payload = {"cart_id": add_to_cart, "payment_mode": "creditcard"}
#     response = requests.post(url, headers=headers, json=payload)
#     assert response.status_code == 200
#     order_id = response.json().get("order_id")
#     print("Order ID:", order_id)
#     return order_id
#
# # ---------- TEST CASES ----------
#
# def test_login(login_user):
#     assert login_user is not None   # token exists
#
#
# def test_add_to_cart(add_to_cart):
#     assert add_to_cart.startswith("CART")   # cart id format check
#
#
# def test_checkout(checkout):
#     assert checkout.startswith("ORDER")   # order id format check
#
# 🔹 How it Works
#
# login_user fixture runs first → returns token.
#
# add_to_cart fixture → takes token, returns cart_id.
#
# checkout fixture → takes cart_id, returns order_id.
#
# Each test case automatically gets the required fixture values.
#
# 🔹 Execution Command
# pytest -v -s test_api_flow.py --alluredir=allure-results
#
#
# Reports will show stepwise chaining with logs like:
#
# Login Token: abc123
# Cart ID: CART567
# Order ID: ORDER890
#
#
# ✅ Interview-ready explanation
#
# “In API test automation, when the output of one API is input for
# another (like login → cart → checkout), I use Pytest fixtures to pass values between test cases.
# Each fixture returns dynamic values (auth token, cart_id, order_id), and subsequent tests consume them.
# This avoids global variables and keeps tests modular, repeatable, and easy to debug.”