import math
import string
import bcrypt
import pyotp

user_database = {}


def is_strong_password(password):
    if len(password) < 8:
        return False

    blacklist = ["123456", "password", "qwerty", "123456789", "Pass123"]
    if password in blacklist:
        return False

    pool_size = 0
    score = 0

    if any(c in string.ascii_lowercase for c in password):
        score += 1
        pool_size += 26
    if any(c in string.ascii_uppercase for c in password):
        score += 1
        pool_size += 26
    if any(c in string.digits for c in password):
        score += 1
        pool_size += 10
    if any(c in string.punctuation for c in password):
        score += 1
        pool_size += 32

    entropy = len(password) * math.log2(pool_size) if pool_size > 0 else 0

    if score < 3 or entropy < 40:
        return False

    return True


def register(username, password):
    if username in user_database:
        print(f"Error: User '{username}' already exists.")
        return False

    if not is_strong_password(password):
        print(f"Error: Password for '{username}' is too weak or too common.")
        return False

    pw_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

    mfa_secret = pyotp.random_base32()

    user_database[username] = {
        "password_hash": pw_hash,
        "totp_secret": mfa_secret,
    }

    print(f"User '{username}' registered successfully!")
    print(f"  Hash: {pw_hash.decode('utf-8')}")
    print(f"  MFA Key: {mfa_secret}\n")
    return True


def login(username, password, mfa_token):
    if username not in user_database:
        print("Login Failed: User not found.")
        return False
    
    account = user_database[username]

    if not bcrypt.checkpw(password.encode("utf-8"), account["password_hash"]):
        print("Login Failed: Incorrect password.")
        return False

    totp_verifier = pyotp.TOTP(account["totp_secret"])
    if not totp_verifier.verify(mfa_token):
        print("Login Failed: Invalid or expired 2FA code.")
        return False

    print(f"Success: Welcome back, {username}!")
    return True


if __name__ == "__main__":
    register("alice", "Pass123")  # Expected: Fails (weak)
    register("bob", "SecureP@ss2026!")  # Expected: Passes (strong)

    print("\n--- Simulating Login Sequence ---")

    bobs_secret = user_database["bob"]["totp_secret"]
    phone_app = pyotp.TOTP(bobs_secret)
    current_token = phone_app.now()

    print(f"Bob's authenticator app reads: {current_token}\n")

    login("bob", "SecureP@ss2026!", current_token)

    login("bob", "SecureP@ss2026!", "000000")