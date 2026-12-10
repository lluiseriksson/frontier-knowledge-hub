"""Exact zero-float verifier for arXiv:2612.09078 (Orbit Norms & Cyclic Cohomology)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def det_3x3(M: list[list[Fraction]]) -> Fraction:
    a, b, c = M[0]
    d, e, f = M[1]
    g, h, i = M[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def det_4x4(M: list[list[Fraction]]) -> Fraction:
    total = Fraction(0)
    for col in range(4):
        sub = [[M[r][c] for c in range(4) if c != col] for r in range(1, 4)]
        sign = Fraction(1 if col % 2 == 0 else -1)
        total += sign * M[0][col] * det_3x3(sub)
    return total


def main() -> None:
    checks_passed = 0

    # Check 1: Circulant determinant Fourier product formula for n=3 and n=4 over Q (eq:fourier-eig, eq:norm-roots)
    c0, c1, c2 = Fraction(3), Fraction(-1, 2), Fraction(5, 3)
    C3 = [
        [c0, c1, c2],
        [c2, c0, c1],
        [c1, c2, c0],
    ]
    d3 = det_3x3(C3)
    fourier_p3 = (c0 + c1 + c2) * (c0**2 + c1**2 + c2**2 - c0 * c1 - c1 * c2 - c2 * c0)
    assert d3 == fourier_p3
    # 4x4 circulant determinant
    d_coeffs = [Fraction(2), Fraction(1), Fraction(-1, 2), Fraction(3)]
    C4 = [[d_coeffs[(j - i) % 4] for j in range(4)] for i in range(4)]
    d4 = det_4x4(C4)
    k0, k1, k2, k3 = d_coeffs
    fourier_p4 = (k0 + k1 + k2 + k3) * (k0 - k1 + k2 - k3) * ((k0 - k2) ** 2 + (k1 - k3) ** 2)
    assert d4 == fourier_p4
    checks_passed += 1

    # Check 2: Finite cyclic G-set orbit decomposition |S| = sum ell(s_i) with ell(s_i) | |G| (thm:orbit-decomp)
    m = 12  # G = Z/12Z acting on indices of a permutation via cyclic powers of shift
    sigma = [1, 2, 0,  4, 5, 6, 3,  8, 9, 10, 11, 7]  # orbits of sizes 3, 4, 5? Wait 5 doesn't divide 12 -> take 3, 3, 6 (divisors of 12!)
    sigma = [1, 2, 0,  4, 5, 3,  7, 8, 9, 10, 11, 6]
    visited = set()
    orbit_lens = []
    for s in range(len(sigma)):
        if s in visited:
            continue
        cur = s
        orb = []
        while cur not in visited:
            visited.add(cur)
            orb.append(cur)
            cur = sigma[cur]
        assert m % len(orb) == 0
        orbit_lens.append(len(orb))
    assert sum(orbit_lens) == len(sigma) and sorted(orbit_lens) == [3, 3, 6]
    checks_passed += 1

    # Check 3: Odd Legendre character L(1, psi) finite Bernoulli-weighted sum mod p = 5 (eq:L1-odd)
    # Quadratic character psi = (. / 5) over F_5^*: psi(1)=1, psi(2)=-1, psi(3)=-1, psi(4)=1 (even!)
    # Take p = 7 where chi(a) = (a / 7) is ODD (chi(-1) = -1)! Values: chi(1,2,4)=1, chi(3,5,6)=-1
    p = 7
    def leg7(a: int) -> int:
        a %= 7
        if a == 0:
            return 0
        return 1 if a in (1, 2, 4) else -1

    assert leg7(p - 1) == -1
    char_weighted_sum = sum(leg7(a) * a for a in range(1, p))
    # Famous class number identity for Q(sqrt(-7)): -(1/7) sum_{a=1}^6 (a/7)*a = h(-7) = 1 => sum == -7!
    assert char_weighted_sum == -p
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.09078",
        "checks": checks_passed,
        "det_c3": str(d3),
        "det_c4": str(d4),
        "orbit_lens": orbit_lens,
        "chi7_sum": char_weighted_sum,
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
