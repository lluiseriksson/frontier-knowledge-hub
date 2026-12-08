"""Zero-float exact rational verification for arXiv:2612.11663 (Resonator Q Coupling)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    pairs = [
        (Fraction(1000), Fraction(1000)),  # critical coupling beta = 1
        (Fraction(1200), Fraction(400)),   # overcoupled beta = 3
        (Fraction(500), Fraction(1500)),   # undercoupled beta = 1/3
        (Fraction(800), Fraction(200)),    # beta = 4
    ]
    for qu, qr in pairs:
        inv_qc = Fraction(1) / qu + Fraction(1) / qr
        qc = Fraction(1) / inv_qc
        assert qc == (qu * qr) / (qu + qr)
        assert qc < qu and qc < qr
        beta_1 = qu / qr
        beta_2 = qu / qc - Fraction(1)
        assert beta_1 == beta_2
        assert qc == qu / (Fraction(1) + beta_1)
        if qu == qr:
            assert beta_1 == 1 and qc == qu / 2
        checks += 1
        certs.append({"qu": str(qu), "qr": str(qr), "qc": str(qc), "beta": str(beta_1)})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
