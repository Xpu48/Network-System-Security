# Week 4 – Malicious Software: Integrity Monitoring & Detection

## What I did

Built a file integrity monitor that records SHA-256 hashes of a folder as a baseline, then detects modified, deleted and new files. Added a signature-based malware scanner that searches files for suspicious patterns (`eval(`, `exec(`, `base64.b64decode`, `socket.connect`). Combined these with a network monitor into a layered defence script that logs alerts to `security_alerts.log`.

Lecture recap quiz: ![Week 4 quiz result](week4_quiz.png)

## Security principles

Integrity monitoring (detecting unauthorised change), signature-based detection, anomaly detection (unusual numbers of connections), and defence in depth, meaning several independent layers so one failure doesn't leave the system unprotected.

## Evidence

`baseline_hashes.csv` holds the recorded baseline. `security_alerts.log` shows the monitor detecting my modified test file `example.py`, flagging two suspicious signatures in it, and raising a network anomaly alert.

## Reflection

The system worked as designed, but testing it showed its limits:
- **The baseline is unprotected.** An attacker who can modify the monitored files could also regenerate `baseline_hashes.csv` and hide their changes. The baseline should be signed (for example with the RSA keys from Week 2) or stored somewhere read-only.
- **Signatures are easy to evade and can flag harmless code.** Writing `eval (` with a space, or building the function name from strings, gets past my patterns. At the same time, harmless code like PyTorch's `model.eval()` would be flagged. This is the classic weakness of signature-based detection and why real tools add heuristics and behavioural analysis.
- **The network threshold needs tuning.** The log recorded 103 connections against a threshold of 15. That's normal for a desktop with a browser open. It counts all established connections, including incoming and localhost ones, so the threshold produces constant false alarms. Anomaly detection only works if it's based on a measured normal level of activity.
- **Subfolders are missed:** `os.listdir` only checks the top level, so malware placed in a subfolder would go unnoticed.

---
[← Back to portfolio overview](../README.md)
