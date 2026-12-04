# Week 5 – Web Security: Automated Vulnerability Scanning

## What I did

Used Wapiti, a black-box web vulnerability scanner, from a Python script to scan my own instance of Google Gruyere, a deliberately vulnerable training app. The script runs the scan, then finds and opens the HTML report.

Lecture recap quiz: ![Week 5 quiz result](week5_quiz.png)

## Security principles

Black-box testing (no access to source code), automated crawling and payload injection, and the OWASP vulnerability classes Wapiti tests for: XSS, SQL injection, command injection, file inclusion, SSRF and insecure headers and cookies. I only scanned my own Gruyere instance, the approved target.

## Evidence

Refer to `proof_report.png` and `gruyere_wapiti_report.html` gives the break down in it's entirety of the 7 issues found across 10 pages.

## Key findings
- The `GRUYERE` session cookie is missing the **HttpOnly** flag, so JavaScript can read it and an XSS attack could steal the session.
- The same cookie is missing the **Secure** flag, so it can be sent over unencrypted HTTP.

## Reflection

This was the most challenging lab, because getting the tool to run took several rounds of debugging:

1. **Wrong target.** My script originally pointed at `https://appspot.com`, Google's whole hosting domain, because the instance part of the URL had been lost. Scanning it would have broken the lab's ethical rules and potentially the Computer Misuse Act. I fixed it to use my own Gruyere instance ID. This showed me how important checking scope is before running any active scan.
2. **Tool not found.** The script looked for `wapiti.exe` in a fixed location that doesn't exist in a virtual environment. I used `shutil.which("wapiti")` to find it wherever it's installed.
3. **Outdated package.** pip had installed Wapiti 3.0.3, which crashed because it uses a `gettext` option removed in Python 3.11. Forcing an upgrade to 3.2.3 fixed it.
4. **Dependency conflict.** Wapiti then crashed inside `passlib`, a library used by its dependency `mitmproxy`. passlib tests bcrypt with a password over 72 bytes, and bcrypt 5.x now rejects that with an error. Pinning `bcrypt==4.0.1` fixed it. This tied directly back to the 72-byte limit from Week 3.
5. **Windows encoding error.** Wapiti's banner contains characters that Windows' default `cp1252` encoding can't represent when output is captured. Setting `PYTHONUTF8=1` for the subprocess fixed it.
6. **Apparent hang.** Capturing the output hid all progress, so the scan looked frozen. Switching to live output showed it was stuck on the `exec` module, which sends time-delay payloads that wait for timeouts. Adding `--max-attack-time 30` limited each module and let the scan complete.

The biggest lesson was that security tools are software too, with their own dependencies and failure modes. Reading tracebacks carefully, working out which package an error really came from, and pinning versions in `requirements.txt` turned a broken setup into one that others can reproduce. I also learned that automated scanners miss things and report false positives, so their output is a starting point for manual testing, not a final answer.

---
[← Back to portfolio overview](../README.md)
