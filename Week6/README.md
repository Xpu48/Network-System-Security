# Week 6 – Penetration Testing: Reconnaissance

## What I did

Passive reconnaissance (resolving a domain and looking up the organisation and location of its IP), black-box header reconnaissance with an HTTP HEAD request, a simple TCP port scanner using sockets, and a service-version scan of my own machine using Nmap.

Lecture recap quiz: ![Week 6 quiz result](week6_quiz.png)

## Security principles

The pentest methodology (planning, reconnaissance, scanning, exploitation, reporting), black-box vs white-box testing, and the difference between passive reconnaissance (public information) and active scanning (sending traffic to the target), which needs permission. All scanning was done against `127.0.0.1`.

## Evidence

Refer to `proof_nmap.png` and `proof_pentool.png` showing the ports on localhost, the `proof_pentest.png` showing the server header.

## Reflection
- My header scan showed the server software (Caddy) but no version number. Hiding the version is a defensive measure, because it stops an attacker matching the server to known vulnerabilities.
- My socket scanner is simple but slow, because it tries each port in turn with a 1-second timeout. That's why real tools like Nmap send many probes at once and use SYN scanning.
- `gather.py` calls its lookup "WHOIS", but the API actually returns IP geolocation. Knowing exactly what a data source provides matters when writing up findings.
- Scope and authorisation are what separate a penetration test from an attack. That point came home to me again with the Week 5 target mistake.

---
[← Back to portfolio overview](../README.md)
