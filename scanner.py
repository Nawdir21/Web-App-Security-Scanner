# scanner.py
'''
Ein sehr einfacher Web-App-Security-Scanner für reflected XSS (GET-Parameter).
– Testet genau einen angegebenen GET-Parameter mit einer XSS-Payload.
– Meldet, wenn die Payload im HTML der Antwort reflektiert wird.
– Gedacht als Lern- und Demo-Tool, nicht als vollwertiger Scanner.
'''


import sys
import argparse
from urllib.parse import urlparse, urlencode, urlunparse, parse_qsl

import requests

SESSION_COOKIES = {
    "PHPSESSID": "2uj85br1onse1qu50nd5vr3mn5",
    "security": "low",
}


def build_url_with_param(base_url: str, param_name: str, payload: str) -> str:
    """Hängt den Payload als GET-Parameter an die URL an."""
    parsed = urlparse(base_url)

    query_params = dict(parse_qsl(parsed.query, keep_blank_values=True))
    query_params[param_name] = payload

    new_query = urlencode(query_params, doseq=True)
    new_parsed = parsed._replace(query=new_query)
    return urlunparse(new_parsed)


def send_request(url: str, timeout: float = 5.0) -> requests.Response | None:
    """Schickt einen GET-Request mit Session-Cookies und gibt die Antwort zurück."""
    try:
        resp = requests.get(url, timeout=timeout, cookies=SESSION_COOKIES)
        return resp
    except requests.RequestException as e:
        print(f"[!] Request-Fehler: {e}")
        return None


def is_payload_reflected(response_text: str, payload: str) -> bool:
    """Prüft, ob der Payload im Response-Body vorkommt."""
    return payload in response_text


def scan_for_xss(base_url: str, param_name: str) -> None:
    print(f"[*] Scanne URL: {base_url}")
    print(f"[*] Parameter: {param_name}")
    print()

    payload = "<script>alert(1)</script>"

    test_url = build_url_with_param(base_url, param_name, payload)
    print(f"[*] Test-URL: {test_url}")

    resp = send_request(test_url)
    if resp is None:
        print("[!] Keine Antwort erhalten.")
        return

    print(f"[*] Statuscode: {resp.status_code}")

    body = resp.text

    if is_payload_reflected(body, payload):
        print("[!!!] Mögliche XSS-Schwachstelle entdeckt!")
    else:
        print("[-] Payload nicht reflektiert. Keine XSS entdeckt (mit diesem Payload).")


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Ein sehr einfacher XSS-Scanner für einen GET-Parameter."
    )
    parser.add_argument(
        "--url",
        required=True,
        help="Ziel-URL (z.B. 'http://localhost:8000/vulnerabilities/xss_r/')",
    )
    parser.add_argument(
        "--param",
        required=True,
        help="Name des GET-Parameters (z.B. 'name')",
    )
    return parser.parse_args(argv)


def main(argv: list[str]) -> None:
    args = parse_args(argv)
    scan_for_xss(args.url, args.param)


if __name__ == "__main__":
    main(sys.argv[1:])