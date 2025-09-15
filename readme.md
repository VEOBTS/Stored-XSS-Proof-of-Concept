<<Project overview>>

This repository contains two small Flask apps demonstrating the same functionality:

vuln/ — intentionally vulnerable: stores raw user input and renders it with | safe (shows stored XSS).

fixed/ — corrected version: sanitizes or escapes input before storing and renders safely.

This project demonstates how stored XSS happens, how to test for it locally, and how to remediate it properly.

<<Repo structure>>
xss_poc/
├─ vuln/
│  ├─ app.py
│  ├─ requirements.txt
│  └─ templates/
│     └─ index.html
└─ fixed/
   ├─ app.py
   ├─ requirements.txt
   └─ templates/
      └─ index.html

<<Prerequisites>>

Python 3.8+

pip (or pipenv / venv)

Basic familiarity with the terminal / PowerShell

Quickstart — run the vulnerable app

Only run locally.

# from repo root
cd xss_poc/vuln
python -m venv venv

# Windows PowerShell:
venv\Scripts\Activate.ps1

# macOS / Linux:
# source venv/bin/activate

pip install -r requirements.txt

python app.py>>to run the application
>>>>>>>>>>>>>>>>>>>>>>>>>>>>

Open your browser at http://localhost:5000. Submit the PoC payload (below) into the form — the page will render it and you should see an alert() popup, demonstrating stored XSS.


Open http://localhost:5001. Submitting the same payload should not execute because input is sanitized/escaped.

PoC payload (harmless)

Use this payload to prove the vulnerability:

<script>alert('XSS')</script>

>>>>>>>>>>>>>>>>>>>>>>>>>>>
Do not use payloads that steal cookies, exfiltrate data, or otherwise harm users. This repo is for defensive learning only.

<<<What was vulnerable>>>

User input was stored in-memory and rendered into the page without escaping.

Result: any stored <script> runs in the browser of anyone viewing the page (classic stored XSS).

<<<How it was fixed>>>

Two safe options are demonstrated in fixed/:

Full escape (plain text) — treat user content as text only. Use markupsafe.escape() or rely on Jinja’s default auto-escaping and do not use | safe. This prevents any HTML from being interpreted by the browser.

Sanitize with a whitelist — if limited HTML is required (e.g., bold, links), sanitize input on receipt using bleach.clean() with an explicit allowed tag/attribute list. Strip everything else.

Both approaches ensure the stored content cannot execute arbitrary JavaScript when rendered.

<<<Modules used for sanitization / escaping>>>

bleach — robust HTML sanitizer that uses a whitelist approach. Useful when you want to allow limited HTML (e.g., <b>, <i>, <a>).

MarkupSafe / Jinja auto-escaping — ensures characters like <, >, & are escaped and rendered as text, not HTML.
