# Networks & System Security Labs

Lab exercises for Weeks 1–9. Written and tested on **Windows** with **Python 3.11**.

Each week has a Readme file that is structured with:
- What I did
- Security principle
- Evidence
- Reflection

## 1. Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 2. Programs to install separately

These are not Python packages, so `pip` won't install them.

- Week 6 Nmap: https://nmap.org/download.html
- Week 8 Process Monitor: https://learn.microsoft.com/sysinternals/downloads/procmon
- Week 9 Ollama: https://ollama.com/download

After installing Ollama, download the models used in Week 9:

```bash
ollama pull smollm2:1.7b
ollama pull gemma3:1b
ollama pull qwen3:1.7b
ollama pull llama3.2
```

## Overall Reflection

Across the module, the most important thing I learned is that **security depends on details as much as on algorithms**. The lab code used strong building blocks (RSA, AES-256, bcrypt, TOTP), but reviewing it revealed weaknesses in how they were used: unsafe deserialisation, missing integrity checks, username enumeration, an unprotected baseline and easily evaded signatures. Recognising the **limitations and trade-offs** of each control was often more instructive than getting it to work.

Several themes came up again and again:
- **Defence in depth:** every single control I built could be bypassed on its own. Signatures miss obfuscated code, salts don't stop brute force, and input filters don't stop paraphrased prompt injection. Layering them is what makes a system resilient.
- **Scope and ethics:** the Week 5 target mistake showed how easily an active scan could hit the wrong system. Checking authorisation before running any tool is now a habit.
- **Reproducibility:** debugging the Wapiti dependency chain showed me why pinned versions and clear setup instructions are a professional requirement, not an optional extra.
- **Testing your tests:** both the BruteForce bug and the stateless poisoning test produced output that *looked* fine but didn't measure what I thought. Checking results critically is a core security skill.

If I continued this work, I would replace AES-CFB with AES-GCM and pickle with a safe format in Week 2, add rate limiting and generic error messages to the Week 3 login system, sign the Week 4 baseline, and build a proper system-prompt leak test for Week 9.

## Use of AI

AI use was fully permitted for this module. I used AI assistants (Google Gemini and Claude) to help debug setup issues (such as the Wapiti dependency problems in Week 5), and draft the README documentation. All labs were run by me, and the evidence screenshots and outputs are from my own machine.
