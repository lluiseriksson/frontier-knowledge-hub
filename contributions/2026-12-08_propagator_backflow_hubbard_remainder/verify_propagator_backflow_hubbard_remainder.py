"""Zero-float exact-Q verifier for arXiv:2612.11302 (Hubbard Propagator Backflow)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_site_identity(nyu: int, nyd: int, nxu: int, nxd: int) -> int:
    assert all(b in (0, 1) for b in (nyu, nyd, nxu, nxd))
    h_full = nyu * nyd
    h_hartree = nxd * nyu + nxu * nyd - nxu * nxd
    rem = h_full - h_hartree
    factored = (nyu - nxu) * (nyd - nxd)
    assert rem == factored
    assert rem in (-1, 0, 1)
    return rem


def main() -> None:
    configs = [
        (Fraction(2, 1), [(1, 1, 0, 0), (1, 0, 0, 1), (0, 1, 1, 1)]),
        (Fraction(4, 1), [(1, 1, 1, 1), (0, 0, 0, 0), (1, 0, 1, 0)]),
        (Fraction(-1, 2), [(0, 1, 1, 0), (1, 0, 0, 1), (1, 1, 1, 0)]),
    ]
    # Exhaustively verify all 16 binary spin pairs
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                for d in (0, 1):
                    r = check_site_identity(a, b, c, d)
                    if (a, b) == (c, d):
                        assert r == 0

    digests = []
    for u_hub, sites in configs:
        rx = u_hub * sum(check_site_identity(*s) for s in sites)
        digests.append({"rx": f"{rx.numerator}/{rx.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(configs)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
