# sast-sandbox

A deliberately vulnerable sample app used to exercise the vulnerability
management platform's **SAST** path (static analysis of source code).

`app.py` contains textbook code-level flaws:

- **CWE-89 — SQL injection** in `get_user()`
- **CWE-78 — OS command injection** in `ping_host()`

The platform should scan this repo with Semgrep and surface these as `code`
findings. (Automated *fixing* of code-level findings is Phase 3.)

> This repo is intentionally insecure. Do not deploy it.
