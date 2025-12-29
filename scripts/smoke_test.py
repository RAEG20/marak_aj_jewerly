"""Smoke test minimal para el proyecto Reflex.

- Verifica que `import app` funciona.
- Hace GET a `/` y a `/_static/logo_marak.png` en localhost:3000 y revisa status 200.

Salida:
- Código 0 si todo OK, 1 si alguna petición falla, 2 si la import falla.
"""
import sys
import os
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError


def check(url: str, timeout: int = 5):
    req = Request(url, headers={"User-Agent": "smoke-test"})
    try:
        with urlopen(req, timeout=timeout) as r:
            status = getattr(r, "status", None) or r.getcode()
            ct = r.headers.get("Content-Type", "")
            length = r.headers.get("Content-Length")
            # lee un trozo para distinguir HTML vs binario
            sample = r.read(64)
            return status, ct, length, sample
    except Exception as e:
        return None, None, None, str(e).encode()


def main():
    # 1) Ensure project root is on sys.path and Import check
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)

    try:
        import app  # noqa: F401
        print("IMPORT: OK")
    except Exception as e:
        print("IMPORT: FAIL", e)
        sys.exit(2)

    # 2) HTTP checks
    base = "http://localhost:3000"
    targets = [base + "/", base + "/_static/logo_marak.png"]
    errors = 0

    for url in targets:
        status, ct, length, sample = check(url)
        if status == 200:
            # simple heuristic: if requesting the png, expect image/ in content-type
            print(f"{url} -> 200 OK | Content-Type: {ct} | Content-Length: {length}")
        else:
            print(f"{url} -> FAIL | status={status} | info={sample!r}")
            errors += 1

    if errors:
        print(f"SMOKE TEST: FAILED ({errors} failed checks)")
        sys.exit(1)
    print("SMOKE TEST: PASSED")
    sys.exit(0)


if __name__ == "__main__":
    main()
