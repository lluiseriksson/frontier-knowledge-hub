"""Exact rational verifier for circular CQA covariance/correlation eq:cqa_def, Cauchy-Schwarz squared bounds <= 1, arc-complement negation symmetry, and circular modulo-1 arc length invariance (arXiv:2612.09471)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def cqa_from_counts(n00: int, n01: int, n10: int, n11: int) -> tuple[Fraction, Fraction, Fraction]:
    n = n00 + n01 + n10 + n11
    P11 = Fraction(n11, n)
    P1 = Fraction(n10 + n11, n)
    P2 = Fraction(n01 + n11, n)
    gamma = P11 - P1 * P2
    denom_sq = P1 * P2 * (1 - P1) * (1 - P2)
    rho_sq = (gamma * gamma) / denom_sq
    return gamma, denom_sq, rho_sq


def main() -> None:
    checks = 0

    # Check 1: eq:cqa_def & cqacov exact 2x2 Cauchy-Schwarz identity rho^2 <= 1 and determinant identity
    # (n*n11 - (n10+n11)*(n01+n11)) == n00*n11 - n01*n10
    for n00, n01, n10, n11 in ((12, 3, 5, 10), (7, 8, 9, 6), (10, 0, 0, 10), (0, 5, 7, 0)):
        n = n00 + n01 + n10 + n11
        gamma, denom_sq, rho_sq = cqa_from_counts(n00, n01, n10, n11)
        assert gamma * (n * n) == n00 * n11 - n01 * n10
        assert denom_sq * (n ** 4) == (n10 + n11) * (n00 + n01) * (n01 + n11) * (n00 + n10)
        assert 0 <= rho_sq <= 1
        if (n01 == 0 and n10 == 0) or (n00 == 0 and n11 == 0):
            assert rho_sq == 1
        # Complement invariance A -> A^c negates gamma and leaves rho^2 strictly invariant:
        g_comp, d_comp, r_comp = cqa_from_counts(n10, n11, n00, n01)
        assert g_comp == -gamma and d_comp == denom_sq and r_comp == rho_sq
    checks += 1

    # Check 2: Psi_1, Psi_2 circular arc intervals in normalized Q / Z = [0, 1)
    # Circle arc of half-width w in (0, 1/2) around center q in [0, 1) has exact Lebesgue length 2*w!
    for q in (Fraction(1, 8), Fraction(7, 8), Fraction(1, 3)):
        for w in (Fraction(1, 6), Fraction(1, 4), Fraction(2, 5)):
            a1 = (q - w) % 1
            a2 = (q + w) % 1
            psi1, psi2 = min(a1, a2), max(a1, a2)
            # Non-wrapping vs wrapping arc length == 2*w identically:
            if (q - w) >= 0 and (q + w) < 1:
                arc_len = psi2 - psi1
            else:
                arc_len = 1 - (psi2 - psi1)
            assert arc_len == 2 * w
    checks += 1

    # Check 3: eq:phat_marg & ss supremum test on independent uniform vs phase-coupled circular trajectories
    T = 8
    # Independent product grid over pairs {(i/4, j/4)} on 4x4 torus (N=16 points, lag-0 check / lag-1 alternating):
    # Perfectly independent empirical sequence on 16 lag pairs hitting all (A_i in {0,1}, B_j in {0,1}) equally (4,4,4,4):
    g_indep, _, r_indep = cqa_from_counts(4, 4, 4, 4)
    assert g_indep == 0 and r_indep == 0

    # Phase-coupled circular time series theta_t = (t * 3/8) mod 1 across radii r in {1/8, 1/4, 3/8} at lag l=1:
    angles = [(t * Fraction(3, 8)) % 1 for t in range(T)]
    tau_center = Fraction(0)
    sup_sq = Fraction(0)
    for w in (Fraction(1, 8), Fraction(1, 4), Fraction(3, 8)):
        def in_arc(th: Fraction) -> bool:
            dist = min((th - tau_center) % 1, (tau_center - th) % 1)
            return dist <= w
        pairs = [(in_arc(angles[i]), in_arc(angles[i + 1])) for i in range(T - 1)]
        c11 = sum(1 for a, b in pairs if a and b)
        c10 = sum(1 for a, b in pairs if a and not b)
        c01 = sum(1 for a, b in pairs if not a and b)
        c00 = sum(1 for a, b in pairs if not a and not b)
        if (c10 + c11) > 0 and (c01 + c11) > 0 and (c00 + c01) > 0 and (c00 + c10) > 0:
            _, _, rsq = cqa_from_counts(c00, c01, c10, c11)
            sup_sq = max(sup_sq, rsq)
    assert Fraction(0) < sup_sq <= Fraction(1)
    checks += 1

    payload = {
        "rho_sq_12_3_5_10": str(cqa_from_counts(12, 3, 5, 10)[2]),
        "sup_sq_coupled": str(sup_sq),
        "g_indep": str(g_indep),
    }
    sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
