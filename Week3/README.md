# Week 3 – Authentication & Password Security

## What I did

Compared MD5, SHA-256 and bcrypt hashing speeds; demonstrated salting and peppering; ran a dictionary attack against unsalted MD5 and SHA-256 hashes; built a password strength analyser using character pools and entropy; implemented TOTP two-factor authentication; and combined these into a registration and login system with bcrypt and 2FA.

Lecture recap quiz: ![Week 3 quiz result](week3_quiz.png)

## Security principles
- **Hashing speed:** MD5 and SHA-256 are designed to be fast, which helps attackers. bcrypt is deliberately slow, with an adjustable cost factor, which makes brute force expensive.
- **Salt:** a unique random value per user means identical passwords produce different hashes, which defeats rainbow tables.
- **Pepper:** a secret stored outside the database, so a stolen database alone is not enough to crack the hashes.
- **2FA (TOTP):** a code derived from a shared secret and the current 30-second window, so a stolen password alone does not grant access.

## Evidence

Refer to `proof_hashes.png` and `proof_alltogether.png` these show the test cases on all corners of this labs completed and executed.

## Reflection
- **Debugging:** my first run of `BruteForce.py` never attacked the SHA-256 hash. I passed `"SHA-256"`, but the code compared against `"sha256"`. `.lower()` doesn't remove the hyphen, so it fell through to "Unsupported hash type". Fixing it taught me to normalise input before comparing strings, and to check the output carefully instead of assuming it worked.
- **Salt is not enough on its own:** salted SHA-256 stops rainbow tables but is still fast to brute-force. That's why a slow algorithm like bcrypt, scrypt or Argon2 is needed.
- **Limits of entropy scoring:** my analyser rates `MyP@ssw0rd` as strong, but it's just "mypassword" with common substitutions, which cracking tools try first. Entropy formulas assume random characters, which human passwords aren't. A tool like `zxcvbn` or a breached-password list such as Have I Been Pwned is more realistic.
- **Login system weaknesses:** my login function gives different messages for "user not found" and "incorrect password", which lets an attacker find out which usernames exist. It also has no rate limiting, so the 6-digit code could be brute-forced, and the same TOTP code can be reused within its window. A production system would use a generic error message, account lockout and replay protection.
- **bcrypt's 72-byte limit:** bcrypt only uses the first 72 bytes of a password.

---
[← Back to portfolio overview](../README.md)
