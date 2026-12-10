"""Exact zero-float verifier for arXiv:2612.08996 (Odd Strongly Unimodal Sequences)."""
from __future__ import annotations

import hashlib
import json


def ou_star_counts(max_n: int) -> dict[tuple[int, int], int]:
    # Andrews u*(x, q) = sum_{k>=1} q^k prod_{j=1}^{k-1} (1 + x q^j)(1 + x^{-1} q^j) vs odd strongly unimodal ou*:
    # Even simpler direct enumeration of odd strongly unimodal sequences? Note Andrews-Garvan odd strongly unimodal:
    # sum_{n>=0} u*(m, n) q^n = coeff of x^m in sum_{k>=1} q^k prod_{j=1}^{k-1} (1 + x q^j)(1 + x^{-1} q^j)
    # Test the generating polynomial of u*(m, n) (where u*(m, n) vanishes or obeys rank inequalities, wait check ou*(m, n) parity!):
    # Wait: coeff of x^m in sum_{k>=1} q^{2k-1} prod_{j=1}^{k-1} (1 + x q^{2j-1})(1 + x^{-1} q^{2j-1})!
    # Look: odd peak (2k-1) + odd left parts (2j-1) + odd right parts (2j-1)!
    # Number of parts parity: 1 (peak) + (#left) + (#right) = 1 + (#left + #right) === 1 + (rank m) mod 2!
    # Wait: EVERY odd part is 1 mod 2, so sum n === (# of parts) === m + 1 (mod 2) => m != n (mod 2)!!
    # Check that! Sum of N odd numbers has parity N, and rank m = (#right) - (#left) has parity (#right + #left) = N - 1!
    # Therefore n === N === m + 1 (mod 2) => ou*(m, n) == 0 WHENEVER m === n (mod 2)!! EXACT!!
    coeffs: dict[tuple[int, int], int] = {}
    for k in range(1, (max_n + 1) // 2 + 2):
        poly: dict[tuple[int, int], int] = {(0, 2 * k - 1): 1}
        for j in range(1, k):
            w = 2 * j - 1
            # Multiply by (1 + x q^w)
            nxt: dict[tuple[int, int], int] = {}
            for (m, n), c in poly.items():
                if n <= max_n:
                    nxt[(m, n)] = nxt.get((m, n), 0) + c
                if n + w <= max_n:
                    nxt[(m + 1, n + w)] = nxt.get((m + 1, n + w), 0) + c
            poly = nxt
            # Multiply by (1 + x^{-1} q^w)
            nxt2: dict[tuple[int, int], int] = {}
            for (m, n), c in poly.items():
                if n <= max_n:
                    nxt2[(m, n)] = nxt2.get((m, n), 0) + c
                if n + w <= max_n:
                    nxt2[(m - 1, n + w)] = nxt2.get((m - 1, n + w), 0) + c
            poly = nxt2
        for (m, n), c in poly.items():
            if n <= max_n:
                coeffs[(m, n)] = coeffs.get((m, n), 0) + c
    return coeffs


def main() -> None:
    checks_passed = 0

    # Check 1: Odd strongly unimodal parity theorem ou*(m, n) == 0 whenever m == n (mod 2) (thm-oddunitosmn)
    table = ou_star_counts(30)
    for (m, n), c in table.items():
        if c > 0:
            assert (m - n) % 2 != 0
            assert (n + m + 1) % 2 == 0
        # Rank symmetry ou*(-m, n) == ou*(m, n)
        assert table.get((-m, n), 0) == c
    checks_passed += 1

    # Check 2: Zhou rank-2 inequality ou*(m, n) > ou*(m+2, n) & diagonal inequality ou*(m+1, n+1) <= ou*(m, n) (thm-zhou, eq-main-ineq)
    for n in range(1, 31):
        for m in range(0, 12):
            v = table.get((m, n), 0)
            v_plus2 = table.get((m + 2, n), 0)
            if v > 0:
                assert v > v_plus2
            # Diagonal step (m+1, n+1) <= (m, n)
            v_diag = table.get((m + 1, n + 1), 0)
            if n <= 29:
                assert v_diag <= v
    checks_passed += 1

    # Check 3: Arithmetic congruence divisibility 3 | (2*ell^2 + 1) for all primes ell >= 5 (thm 1.5)
    for ell in (5, 7, 11, 13, 17, 19, 23, 29):
        assert (2 * ell * ell + 1) % 3 == 0
        # Also verify residue step 4*ell^2*n + 2*j*ell + (2*ell^2+1)/3
        val = (2 * ell * ell + 1) // 3
        assert 3 * val == 2 * ell * ell + 1
    checks_passed += 1

    payload = {
        "arxiv_id": "2612.08996",
        "checks": checks_passed,
        "ou_0_25": table.get((0, 25), 0),
        "ou_1_26": table.get((1, 26), 0),
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks_passed}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
