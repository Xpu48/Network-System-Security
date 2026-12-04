# Week 8 – Reverse Engineering: Static Malware Analysis

## What I did

Performed static analysis on a known safe binary (Sysinternals Process Monitor) and on `notepad.exe`. I calculated MD5, SHA-1 and SHA-256 hashes, extracted printable strings, parsed the PE header (entry point, image base, imported DLLs and functions), searched for indicators of compromise (URLs and IP addresses), and ran a YARA rule.

## Security principles

Static analysis examines a file without running it, which is safe and fast. Hashes identify a sample and allow lookups on threat-intelligence sites. Imports reveal a program's capabilities: for example, networking or process-injection APIs are red flags. YARA lets analysts write reusable detection rules.

## Evidence

Refer to `proof_alltogether.png` this has all other python files put all into one.

## Reflection
- **Missed strings:** my string extractor only finds ASCII text. Windows programs store many strings as UTF-16, so a large share of useful strings are missed. Tools like FLOSS or `strings -el` handle both.
- **False positives in IOC extraction:** the IP regex matches version numbers and impossible addresses like `999.1.2.3`. Every match should be checked, for example with Python's `ipaddress` module.
- **The YARA rule is too broad:** a rule matching `"http"` hits almost every executable, so it shows how YARA works but would be useless for detection. Good rules combine several specific strings with conditions.
- **Packed and .NET files:** these may have no standard import table, so `pefile` raises an error. Real malware is often packed specifically to defeat this kind of static analysis, which is why dynamic analysis in a sandbox is used alongside it.
- Using a known safe binary was the right choice for learning. Real samples should only be analysed in an isolated VM with no network access.

---
[← Back to portfolio overview](../README.md)
