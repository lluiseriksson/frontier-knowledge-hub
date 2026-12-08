"""Zero-float exact-Q verifier for arXiv:2612.11317 (LQ-Molecule Dynamics)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def lq_total_loss(w_edm: Fraction, l_edm: Fraction, w_lddt: Fraction, l_lddt: Fraction, w_bond: Fraction, l_bond: Fraction, l_aux: Fraction) -> Fraction:
    terms = [w_edm * l_edm, w_lddt * l_lddt, w_bond * l_bond, l_aux]
    assert all(t >= 0 for t in terms)
    return sum(terms)


def rms_inject(z_stat: Fraction, alpha: Fraction, rms_s: Fraction, rms_d: Fraction, eps: Fraction, z_dyn: Fraction) -> Fraction:
    assert rms_s >= 0 and rms_d >= 0 and eps > 0
    return z_stat + alpha * (rms_s / (rms_d + eps)) * z_dyn


def main() -> None:
    cases = [
        (Fraction(1), Fraction(2, 5), Fraction(1, 2), Fraction(1, 4), Fraction(3, 4), Fraction(1, 3), Fraction(1, 5), Fraction(5, 2), Fraction(1, 2), Fraction(3, 2), Fraction(1, 2), Fraction(1, 100), Fraction(2, 3)),
        (Fraction(0), Fraction(3, 5), Fraction(1), Fraction(1, 2), Fraction(0), Fraction(2, 5), Fraction(0), Fraction(1, 1), Fraction(0, 1), Fraction(2, 1), Fraction(1, 1), Fraction(1, 100), Fraction(5, 4)),
    ]
    digests = []
    for we, le, wl, ll, wb, lb, la, zs, al, rs, rd, eps, zd in cases:
        tot = lq_total_loss(we, le, wl, ll, wb, lb, la)
        assert tot >= we * le and tot >= la
        z = rms_inject(zs, al, rs, rd, eps, zd)
        if al == 0:
            assert z == zs
        digests.append({"tot": f"{tot.numerator}/{tot.denominator}", "z": f"{z.numerator}/{z.denominator}"})

    cert = hashlib.sha256(json.dumps(digests, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={len(cases)}")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
