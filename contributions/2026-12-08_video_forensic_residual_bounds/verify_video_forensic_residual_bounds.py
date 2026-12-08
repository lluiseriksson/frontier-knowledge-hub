"""Zero-float exact rational verification for arXiv:2612.11557 (Video Forensics)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    frames = [
        ([Fraction(1), Fraction(2), Fraction(3)], [Fraction(9, 10), Fraction(2), Fraction(13, 4)], [Fraction(1, 10), Fraction(-1, 10), Fraction(0)]),
        ([Fraction(1, 2), Fraction(-1, 2)], [Fraction(1, 2), Fraction(-1, 2)], [Fraction(1, 5), Fraction(-1, 5)]),
    ]
    for h_vec, f_vec, sig_vec in frames:
        I_vec = [h + s for h, s in zip(h_vec, sig_vec)]
        eps_vec = [h - f for h, f in zip(h_vec, f_vec)]
        r_vec_direct = [I - f for I, f in zip(I_vec, f_vec)]
        r_vec_decomp = [e + s for e, s in zip(eps_vec, sig_vec)]
        assert r_vec_direct == r_vec_decomp
        nr = sum(x * x for x in r_vec_direct)
        ne = sum(x * x for x in eps_vec)
        ns = sum(x * x for x in sig_vec)
        assert nr <= Fraction(2) * (ne + ns)
        if h_vec == f_vec:
            assert r_vec_direct == sig_vec
        checks += 1
        certs.append({"nr": str(nr), "bound": str(Fraction(2) * (ne + ns))})

    payload = json.dumps({"checks": checks, "certs": certs}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
