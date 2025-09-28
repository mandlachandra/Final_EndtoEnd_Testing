# Good question 🙌 — in API automation, many systems (including Michaels-like apps) use Bearer Tokens (JWTs) for authentication.
#
# Since tokens expire (say every 30 mins or 1 hr), you need to regenerate them at regular intervals during your automation runs.
#
# Here’s how we usually handle it:
#
# 🔹 1. Token Generation API
#
# Most systems provide a login/auth API like:
#
# POST /auth/login
# {
#    "username": "test_user",
#    "password": "Password123"
# }
#
#
# 👉 Response:
#
# {
#    "token": "eyJhbGciOiJIUzI1NiIsInR..."
# }
#
# 🔹 2. Create a Utility Function for Token
# import requests
# import time
#
# BASE_URL = "https://api.michaels.com"
#
# def generate_token():
#     url = f"{BASE_URL}/auth/login"
#     payload = {"username": "test_user", "password": "Password123"}
#     response = requests.post(url, json=payload)
#     response.raise_for_status()
#     token = response.json().get("token")
#     return token
#
# 🔹 3. Store & Refresh Token at Intervals
#
# You can cache token with expiry and regenerate it if expired.
#
# class TokenManager:
#     def __init__(self):
#         self.token = None
#         self.expiry_time = 0  # in seconds
#
#     def get_token(self):
#         current_time = time.time()
#         if self.token is None or current_time >= self.expiry_time:
#             print("Generating new token...")
#             self.token = generate_token()
#             self.expiry_time = current_time + 1800  # 30 mins validity
#         return self.token
#
#
# # Singleton token manager
# token_manager = TokenManager()
#
# 🔹 4. Use in Tests (Fixture)
# import pytest
#
# @pytest.fixture(scope="session")
# def bearer_token():
#     return token_manager.get_token()
#
#
# Now in test cases 👇
#
# def test_get_user(bearer_token):
#     headers = {"Authorization": f"Bearer {bearer_token}"}
#     response = requests.get(f"{BASE_URL}/users/me", headers=headers)
#     assert response.status_code == 200
#
# 🔹 5. If Token Must Auto-Refresh in Long Runs
#
# You can use a background thread or scheduled job to refresh token automatically while tests are running.
#
# import threading
#
# def auto_refresh_token():
#     while True:
#         token_manager.get_token()
#         time.sleep(1700)  # refresh before expiry (say every 28 mins)
#
# threading.Thread(target=auto_refresh_token, daemon=True).start()
#
#
# ✅ Interview-ready explanation
#
# “Since Bearer tokens expire after some time, I handle it using a TokenManager utility that caches the token
# and checks expiry. Before each API call, I validate if the token is still valid; if not,
# I regenerate a new one using the login API. This way, my test suite can run for hours without token failures.
# In Jenkins, this is especially useful during long regression runs.”