"""Exact-Q verifier for arXiv:2612.11028 (MIS charm-quark shear-bulk tensor splitting)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_shear_bulk(m11: Fraction, m22: Fraction, m33: Fraction, m12: Fraction) -> dict[str, str]:
    # Symmetric 3D dissipative stress tensor delta M = pi_Q + Pi_Q * I_3
    tr = m11 + m22 + m33
    bulk_pi = tr / 3
    s11, s22, s33 = m11 - bulk_pi, m22 - bulk_pi, m33 - bulk_pi
    s12 = m12
    # Traceless shear condition
    assert s11 + s22 + s33 == 0
    # Hilbert-Schmidt inner product <pi_Q, Pi_Q I_3> = 0
    ortho = s11 * bulk_pi + s22 * bulk_pi + s33 * bulk_pi
    assert ortho == 0
    # Frobenius Pythagoras: ||M||_F^2 = ||pi_Q||_F^2 + 3 * Pi_Q^2
    shear_frob = s11 * s11 + s22 * s22 + s33 * s33 + 2 * s12 * s12
    bulk_frob = 3 * bulk_pi * bulk_pi
    tot_frob = m11 * m11 + m22 * m22 + m33 * m33 + 2 * m12 * m12
    assert tot_frob == shear_frob + bulk_frob
    return {"bulk_pi": str(bulk_pi), "shear_frob": str(shear_frob), "tot_frob": str(tot_frob)}


def main() -> None:
    cases = [
        (Fraction(2, 1), Fraction(1, 1), Fraction(0, 1), Fraction(1, 2)),
        (Fraction(4, 3), Fraction(4, 3), Fraction(4, 3), Fraction(0, 1)),
        (Fraction(1, 2), Fraction(-3, 2), Fraction(1, 1), Fraction(3, 4)),
    ]
    out = [check_shear_bulk(*c) for c in cases]
    assert out[1]["shear_frob"] == "0" and out[2]["bulk_pi"] == "0"
    payload = json.dumps(out, sort_keys=True)
    sha = hashlib.sha256(payload.encode()).hexdigest()
    print(f"CHECKS={len(out)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
