import time
import pyotp

secret_key = pyotp.random_base32()
print(f"Generated Secret Key: {secret_key}\n")

totp = pyotp.TOTP(secret_key)

provisioning_url = totp.provisioning_uri(
    name="user@example.com", issuer_name="SecureApp"
)
print("[Provisioning URI / QR Code Data]")
print(f"{provisioning_url}\n")

current_code = totp.now()
print("[Token Generation]")
print(f"Current 6-Digit Code: {current_code}\n")

print("[Verification System Testing]")

is_valid_now = totp.verify(current_code)
print(f"Verifying code '{current_code}' immediately: Valid = {is_valid_now}")

is_valid_wrong = totp.verify("123456")
print(f"Verifying incorrect code '123456': Valid = {is_valid_wrong}")

print("\nWaiting 30 seconds for the token to expire...")
time.sleep(30)

is_valid_expired = totp.verify(current_code)
print(f"Verifying old code '{current_code}' after 30s: Valid = {is_valid_expired}")
print(f"New current valid token is now: {totp.now()}")