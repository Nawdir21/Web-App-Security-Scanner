# Mini XSS Scanner (Reflected GET)

This repository contains a small learning project:  
a simple web application security scanner that tests a single GET parameter for **reflected XSS**.

The goal is not to compete with real tools like Burp or OWASP ZAP,  
but to understand how such tools **basically work under the hood**.

---

## Features

- Sends a crafted XSS payload via a chosen GET parameter
- Checks whether the payload is reflected in the HTTP response body
- CLI interface: `--url` and `--param`
- Designed to work with intentionally vulnerable targets (e.g. DVWA)

Current limitations (by design, for simplicity):

- Only one XSS payload (e.g. `<script>alert(1)</script>`)
- Only reflected XSS via GET parameters
- No automatic crawling or parameter discovery
- Authentication is handled via manually provided cookies

---

## How it works (conceptually)

1. You provide:
   - a **base URL**, e.g. `http://localhost:8000/vulnerabilities/xss_r/`
   - the name of a **GET parameter**, e.g. `name`

2. The scanner builds a URL like:
http://localhost:8000/vulnerabilities/xss_r/?name=alert(1)

3. It sends an HTTP GET request using `requests`.

4. It inspects the HTML response and checks whether the exact payload string
appears in the response body.

5. If the payload is reflected, the tool reports a **potential XSS vulnerability**.

Note: This is a very simple reflection check and not a full XSS exploitation engine.
It is meant for learning and for demonstrating the idea, not for production use.

---

## Installation

Tested with **Python 3.11+**.

```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>

python3 -m venv venv
source venv/bin/activate  # on macOS / Linux

pip install -r requirements.txt


```
Usage
Basic usage:
```
python scanner.py --url "http://localhost:8000/vulnerabilities/xss_r/" --param "name"
```

If the payload <script>alert(1)</script> is reflected in the response body,
the tool will print a message like:

[!!!] Possible XSS vulnerability detected!

Ethics & legal note

This tool is strictly intended for:
	•	learning purposes
	•	use against intentionally vulnerable targets (DVWA, WebGoat, etc.)
	•	systems where you have explicit permission to test

Do not use this tool against systems you do not own or do not have
written permission to test. Unauthorized security testing can be illegal.
