# Week 7 – IoT & Cloud Security

## Overview

There was no practical lab this week; it was a theory week. My full lecture notes are in `Week 7 Lecture Notes.pdf`. Below I summarise the key security ideas and link them to the practical work from my other weeks.

Lecture recap quiz: ![Week 7 quiz result](week7_quiz.png)

## Key concepts

### IoT security
IoT devices are physical devices with sensors, actuators and network connectivity, built on microcontrollers or single-board computers. They are hard to secure for several reasons:

- **Constrained resources:** limited CPU, memory and battery make strong encryption and regular updates difficult. Lightweight cryptography such as ECC and ChaCha20 exists for this reason.
- **Insecure defaults:** devices often ship with default passwords and unnecessary services enabled. The **Mirai botnet** exploited exactly this, taking over hundreds of thousands of devices using default credentials.
- **No update mechanism:** many devices are never patched during their lifetime, so known vulnerabilities stay open.
- **Physical exposure:** devices are often deployed in unsecured places, where they can be tampered with or stolen.
- **Network risks:** unencrypted traffic allows man-in-the-middle attacks, IoT protocols such as Zigbee and Bluetooth LE have known weaknesses, and IoT devices on the same network as critical systems give attackers a route to move further into the network.

**Key defences:** security by design, secure boot and TPMs, unique device identities with certificate-based authentication, forcing a password change on first use, signed firmware updates, TLS/DTLS encryption, and network segmentation (separate VLANs for IoT devices).

### Cloud security
- **Shared responsibility model:** the cloud provider secures the cloud itself (hardware, facilities, infrastructure); the customer secures what they put *in* the cloud (data, applications, access management). Misunderstanding this split is a major cause of incidents.
- **Misconfiguration** is the leading cause of cloud breaches, for example publicly exposed storage buckets, overly permissive firewall rules and disabled logging.
- **Identity and access management:** stolen credentials, privilege escalation and policies that grant more access than needed.
- **Other risks:** insecure APIs, account hijacking (phishing, credential stuffing), insider threats, data sovereignty (GDPR) and vendor lock-in.

**Key defences:** encryption at rest (AES-256) and in transit (TLS 1.2+), proper key management, least-privilege IAM with MFA, infrastructure as code with configuration scanning, centralised logging and SIEM, and frameworks such as CIS Benchmarks, the CSA Cloud Controls Matrix and NIST SP 800-144.

## Reflection

Although there was no lab, almost every IoT and cloud risk from this week had already come up in my practical work:

- **Default and weak credentials (Mirai) → Week 3.** My password strength checker and bcrypt login system address the same problem as Mirai: guessable credentials. The lecture's "force a password change on first use" is the IoT version of the weak-password rejection I built.
- **No integrity checks / data tampering → Weeks 2 and 4.** The lecture warns that sensor data can be manipulated without integrity checks. I saw the same issue in Week 2, where AES-CFB has no integrity protection, and in Week 4, where my hash-based integrity monitor detects tampering but its own baseline file is unprotected. Signed firmware updates solve the same problem I identified there: the thing you trust must itself be protected.
- **Minimal attack surface → Week 6.** "Disable unnecessary services and ports" is exactly what my port scans measure. Finding only closed ports on localhost, and seeing port 8080 appear the moment I started a server, showed me how every running service adds to the attack surface.
- **Misconfiguration → Week 5.** Most of what Wapiti found on Gruyere were configuration issues (missing HttpOnly and Secure cookie flags, no HSTS, no CSP), not coding bugs. That matches the lecture's point that misconfiguration, not complex exploits, causes most cloud incidents. These are cheap to fix but easy to forget.
- **Secrets management → my own repository.** The lecture says never to hardcode credentials. My Week 3 pepper is hardcoded in the source, and this public repo contains a private key and my Gruyere instance ID. They are harmless lab values, but in a real system each would be a serious mistake. A secrets manager or environment variables would be the correct approach.
- **Monitoring and anomaly detection → Week 4.** My defence monitor flagged 103 connections against a threshold of 15, which shows the lecture's point that anomaly detection only works when it is tuned to a measured baseline. At IoT scale, with thousands of devices, that tuning becomes even harder.

The main lesson was that IoT and cloud environments don't need new security principles. They need the same ones (strong authentication, integrity, least privilege, minimal attack surface, monitoring) applied under harder conditions: devices with limited resources that can't easily be patched, and cloud infrastructure where one misconfiguration can expose everything.

---
[← Back to portfolio overview](../README.md)
