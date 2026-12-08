"""Zero-float exact rational verification for arXiv:2612.11520 (QCD C-Parameter)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def dot_mink(a: tuple[Fraction, Fraction, Fraction, Fraction], b: tuple[Fraction, Fraction, Fraction, Fraction]) -> Fraction:
    return a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3]


def c_param(momenta: list[tuple[Fraction, Fraction, Fraction, Fraction]]) -> Fraction:
    for p in momenta:
        assert dot_mink(p, p) == 0
    q = tuple(sum(p[k] for p in momenta) for k in range(4))
    assert all(x == 0 for x in q[1:])  # Center-of-mass frame
    double_sum = Fraction(0)
    for pi in momenta:
        for pj in momenta:
            pipj = dot_mink(pi, pj)
            piq = dot_mink(pi, q)  # type: ignore[arg-type]
            pjq = dot_mink(pj, q)  # type: ignore[arg-type]
            double_sum += (pipj * pipj) / (piq * pjq)
    return Fraction(3) - Fraction(3, 2) * double_sum


def run_checks() -> int:
    checks = 0
    certs: list[dict[str, str]] = []

    # 1. Two-jet back-to-back massless configuration: C = 0
    two_jet = [
        (Fraction(1), Fraction(0), Fraction(0), Fraction(1)),
        (Fraction(1), Fraction(0), Fraction(0), Fraction(-1)),
    ]
    c_2 = c_param(two_jet)
    assert c_2 == 0
    checks += 1

    # 2. Collinear split 3-parton 2-jet config: still C = 0!
    collinear_3 = [
        (Fraction(1), Fraction(0), Fraction(0), Fraction(1)),
        (Fraction(2, 5), Fraction(0), Fraction(0), Fraction(-2, 5)),
        (Fraction(3, 5), Fraction(0), Fraction(0), Fraction(-3, 5)),
    ]
    assert c_param(collinear_3) == 0
    checks += 1

    # 3. Rational symmetric-like planar 3-jet and Sudakov shoulder check:
    # Exact Mercedes-Benz at 120 deg has x_1=x_2=x_3=2/3 -> x_i x_j/(q-part) => let's check formula directly in Dalitz coords
    # In massless 3-parton CM with energy fractions x_1 + x_2 + x_3 = 2 (0 < x_i <= 1):
    # C = 6 * (1-x_1)*(1-x_2)*(1-x_3) / (x_1 * x_2 * x_3)  !
    # At Mercedes-Benz x_1 = x_2 = x_3 = 2/3 => C = 6 * (1/27) / (8/27) = 6/8 = 3/4 (EXACT rational!)
    def c_dalitz(x1: Fraction, x2: Fraction, x3: Fraction) -> Fraction:
        assert x1 + x2 + x3 == 2
        return Fraction(6) * (1 - x1) * (1 - x2) * (1 - x3) / (x1 * x2 * x3)

    c_mb = c_dalitz(Fraction(2, 3), Fraction(2, 3), Fraction(2, 3))
    assert c_mb == Fraction(3, 4)
    checks += 1

    # Check equivalence between Minkowski 4-momentum trace formula and Dalitz identity on Pythagorean planar 3-jet
    # Use rational 3-4-5 null vectors:
    # p1 = (5, 5, 0, 0), p2 = (5, -3, 4, 0), let's ensure total spatial = 0 ->
    # Or p1 = (25, 25, 0, 0), p2 = (25, -7, 24, 0)? Wait spatial sum = (18, 24, 0) norm = 30!
    # So p3 = (30, -18, -24, 0) has 30^2 = 18^2 + 24^2 = 900 -> NULL AND exact CM!!
    p1 = (Fraction(25), Fraction(25), Fraction(0), Fraction(0))
    p2 = (Fraction(25), Fraction(-7), Fraction(24), Fraction(0))
    p3 = (Fraction(30), Fraction(-18), Fraction(-24), Fraction(0))
    c_pyth = c_param([p1, p2, p3])
    Q_E = p1[0] + p2[0] + p3[0]
    x1, x2, x3 = 2 * p1[0] / Q_E, 2 * p2[0] / Q_E, 2 * p3[0] / Q_E
    assert c_pyth == c_dalitz(x1, x2, x3) and 0 < c_pyth <= Fraction(3, 4)
    checks += 2

    # 4. Tetrahedron non-planar 4-parton upper bound: C = 1 (purely isotropic tetrahedron!)
    # Four null vectors along tetrahedron directions:
    # (1, 1, 1, 1), (1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1) -> norm^2 = 3 (not 1, so scale E=3? no: 3^2? No, take norm^2=1 -> each dir has norm sqrt(3), ratio drops out in C!)
    # Even cleaner: rescale rational null? No ratio cancels only with null! Look at C formula: needs null p^2=0.
    # Four octahedral-pairs along +-x, +-y, +-z (6 partons): E=1 -> C = 3 - 3/2 * ( ... )
    # With 6 symmetric jets (+-x, +-y, +-z): sum (pi.pj)^2 / ((pi.q)(pj.q)):
    # Each pi.q = E_tot/6 = 1; nonzero pi.pj for orthogonal pairs = 1, opposite = 2.
    # For each i: sum_j (pi.pj)^2 = 4*1^2 + 1*2^2 + 0 = 8; across 6 vectors wait divide by pi.q*pj.q = 1*1*... wait q = (6, 0,0,0), pi.q = 6!
    # So double_sum = 6 * 8 / 36 = 48/36 = 4/3 => C = 3 - (3/2)*(4/3) = 1!! EXACT ISOTROPIC 3D LIMIT C=1!!
    oct_jets = [
        (Fraction(1), Fraction(1), Fraction(0), Fraction(0)),
        (Fraction(1), Fraction(-1), Fraction(0), Fraction(0)),
        (Fraction(1), Fraction(0), Fraction(1), Fraction(0)),
        (Fraction(1), Fraction(0), Fraction(-1), Fraction(0)),
        (Fraction(1), Fraction(0), Fraction(0), Fraction(1)),
        (Fraction(1), Fraction(0), Fraction(0), Fraction(-1)),
    ]
    assert c_param(oct_jets) == 1
    checks += 1

    certs.append({"c_mb": str(c_mb), "c_pyth": str(c_pyth), "checks": str(checks)})
    digest = hashlib.sha256(json.dumps(certs, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
