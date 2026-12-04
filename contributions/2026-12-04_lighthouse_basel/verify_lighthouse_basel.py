"""Pure-stdlib zero-float cyclotomic & rational verifier for arXiv:2612.05734 (Cycle #369).

Paper: An Alternative Proof in ACL2(r) of Euler's Solution to the Basel Problem
       (arXiv:2612.05734, cs.LO).

Uses exact cyclotomic field arithmetic Q(zeta_{2^{n+1}}) = Q[x] / (x^{2^n} + 1)
via polynomial extended Euclidean inversion (ZERO floats!) to verify:
  1. Lighthouse Key Lemma (eq:sum-roots):
       omega_n = sum_{k=1}^{2^{n-1}} 1 / |1 - zeta_{2^{n+1}}^{2k-1}|^2 == 2^{2n-3}
     verified identically in Q(zeta_{2^{n+1}}) for n = 1, 2, 3, 4, 5, along with
     quadrant conjugate symmetry (paired-omega-terms) and the point-wise
     doubling identity 1/|1-z|^2 + 1/|1+z|^2 == 4/|1-z^2|^2.
  2. Series bounds & Cauchy tails (sec:series): exact rational integral squeeze
     1/(i+1)^2 <= 1/i - 1/(i+1) <= 1/i^2, gross upper bound <= 2 - 1/n < 2,
     and tail bound sum_{i=m+1}^{n-1} 1/i^2 <= 1/m - 1/(n-1).
  3. Algebraic Taylor inequality (sec:subtleties):
     (1 - x^2/6)^2 * (1 + x^2) - 1 == x^2 * (3 - x^2) * (8 - x^2) / 36 > 0
     for 0 < x^2 < 3, together with Archimedes/rational pi bound (pi/2)^2 < 3.
  4. Exact odd-even splitting identity (sec:putting-together):
       basel_odds(1, n) + (1/4) * basel_series(1, n) == basel_series(1, 2*n - 1)
     verified across n = 1..60, plus finite two-sided convergence squeeze
     pi^2/8 - pi^2/2^{n+3} <= basel_odds(1, 2^{n-1}+1) <= pi^2/8 over Q
     from certified rational bounds for pi.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path
from typing import Dict, List


def poly_trim(a: List[Fraction]) -> List[Fraction]:
    c = list(a)
    while c and c[-1] == 0:
        c.pop()
    return c


def poly_add(a: List[Fraction], b: List[Fraction]) -> List[Fraction]:
    n = max(len(a), len(b))
    out = [Fraction(0)] * n
    for i, v in enumerate(a):
        out[i] += v
    for i, v in enumerate(b):
        out[i] += v
    return poly_trim(out)


def poly_sub(a: List[Fraction], b: List[Fraction]) -> List[Fraction]:
    n = max(len(a), len(b))
    out = [Fraction(0)] * n
    for i, v in enumerate(a):
        out[i] += v
    for i, v in enumerate(b):
        out[i] -= v
    return poly_trim(out)


def poly_mul(a: List[Fraction], b: List[Fraction]) -> List[Fraction]:
    a = poly_trim(a)
    b = poly_trim(b)
    if not a or not b:
        return []
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i + j] += ai * bj
    return poly_trim(out)


def poly_divmod(a: List[Fraction], b: List[Fraction]) -> tuple[List[Fraction], List[Fraction]]:
    a = poly_trim(a)
    b = poly_trim(b)
    assert b, "Zero divisor polynomial"
    if len(a) < len(b):
        return [], a
    rem = list(a)
    deg_b = len(b) - 1
    lc_b = b[-1]
    q = [Fraction(0)] * (len(a) - deg_b)
    for k in range(len(a) - 1, deg_b - 1, -1):
        coeff = rem[k] / lc_b
        if coeff != 0:
            q[k - deg_b] = coeff
            for j in range(len(b)):
                rem[k - deg_b + j] -= coeff * b[j]
    return poly_trim(q), poly_trim(rem)


def poly_inv_mod(a: List[Fraction], mod_poly: List[Fraction]) -> List[Fraction]:
    """Extended Euclidean algorithm in Q[x] / (mod_poly)."""
    r0, r1 = poly_trim(mod_poly), poly_trim(a)
    t0, t1 = [], [Fraction(1)]
    while r1:
        q, r2 = poly_divmod(r0, r1)
        t2 = poly_sub(t0, poly_mul(q, t1))
        r0, r1 = r1, r2
        t0, t1 = t1, t2
    assert len(r0) == 1 and r0[0] != 0, "Element not invertible in field"
    scale = Fraction(1) / r0[0]
    inv = [c * scale for c in t0]
    _, chk = poly_divmod(poly_mul(a, inv), mod_poly)
    assert chk == [Fraction(1)]
    return inv


def zeta_pow(k: int, half_order: int) -> List[Fraction]:
    """Return zeta_{2*half_order}^k in Q[x]/(x^{half_order} + 1)."""
    k_mod = k % (2 * half_order)
    if k_mod < half_order:
        out = [Fraction(0)] * (k_mod + 1)
        out[k_mod] = Fraction(1)
        return out
    r = k_mod - half_order
    out = [Fraction(0)] * (r + 1)
    out[r] = Fraction(-1)
    return out


def norm_sq_one_minus_z(k: int, half_order: int) -> List[Fraction]:
    """|1 - zeta^k|^2 = (1 - zeta^k)*(1 - zeta^{-k}) = 2 - zeta^k - zeta^{-k} in Q[x]/(x^d+1)."""
    zk = zeta_pow(k, half_order)
    zmk = zeta_pow(-k, half_order)
    return poly_sub([Fraction(2)], poly_add(zk, zmk))


def norm_sq_one_plus_z(k: int, half_order: int) -> List[Fraction]:
    """|1 + zeta^k|^2 = (1 + zeta^k)*(1 + zeta^{-k}) = 2 + zeta^k + zeta^{-k} in Q[x]/(x^d+1)."""
    zk = zeta_pow(k, half_order)
    zmk = zeta_pow(-k, half_order)
    return poly_add([Fraction(2)], poly_add(zk, zmk))


def verify_lighthouse_key_lemma() -> Dict[str, int]:
    """Verify paired-omega-terms, pairing identity, and omega_n == 2^{2n-3} in Q(zeta_{2^{n+1}})."""
    term_checks = 0
    symmetry_checks = 0
    n_levels = 5  # up to n=5 (2^5 = 32-th roots of unity, deg 16 cyclotomic field)
    for n in range(1, n_levels + 1):
        half_order = 2 ** n  # Phi_{2^{n+1}}(x) = x^{2^n} + 1
        mod_poly = [Fraction(1)] + [Fraction(0)] * (half_order - 1) + [Fraction(1)]

        count = 2 ** (n - 1)
        # 1. Verify paired-omega-terms & conjugate quadrant symmetry for k = 1..count
        sum_omega: List[Fraction] = []
        for k in range(1, count + 1):
            idx = 2 * k - 1
            denom_minus = norm_sq_one_minus_z(idx, half_order)
            inv_minus = poly_inv_mod(denom_minus, mod_poly)
            sum_omega = poly_add(sum_omega, inv_minus)

            # Quadrant pairing: k' = count + k corresponds to idx + 2^n => zeta -> -zeta
            denom_shifted = norm_sq_one_minus_z(idx + half_order, half_order)
            denom_plus = norm_sq_one_plus_z(idx, half_order)
            assert denom_shifted == denom_plus
            symmetry_checks += 1

            # Pointwise doubling identity: 1/|1-z|^2 + 1/|1+z|^2 == 4 / |1 - z^2|^2
            inv_plus = poly_inv_mod(denom_plus, mod_poly)
            lhs = poly_add(inv_minus, inv_plus)
            denom_sq = norm_sq_one_minus_z(2 * idx, half_order)
            inv_sq = poly_inv_mod(denom_sq, mod_poly)
            rhs = poly_mul([Fraction(4)], inv_sq)
            assert lhs == rhs
            term_checks += 1

        expected = Fraction(2 ** (2 * n - 3)) if 2 * n - 3 >= 0 else Fraction(1, 2 ** (3 - 2 * n))
        assert sum_omega == [expected], f"omega_{n} failed: {sum_omega} != {expected}"

    return {
        "n_levels_exact_cyclotomic": n_levels,
        "pointwise_doubling_checks": term_checks,
        "quadrant_symmetry_checks": symmetry_checks,
    }


def basel_series(i: int, n: int) -> Fraction:
    """Partial sum sum_{k=i}^{n-1} 1/k^2 matching ACL2 (basel-series i n)."""
    return sum((Fraction(1, k * k) for k in range(i, n)), Fraction(0))


def basel_odds(i: int, n: int) -> Fraction:
    """Partial odd sum sum_{k=i}^{n-1} 1/(2k-1)^2 matching ACL2 (basel-odds i n)."""
    return sum((Fraction(1, (2 * k - 1) ** 2) for k in range(i, n)), Fraction(0))


def verify_series_bounds_and_split() -> Dict[str, int]:
    """Verify integral bounds, Cauchy tail bounds, Taylor algebraic bound, and odd-even splitting."""
    integral_checks = 0
    for n in range(2, 61):
        # Termwise integral bounds: 1/(i+1)^2 <= 1/i - 1/(i+1) <= 1/i^2
        for i in range(1, n):
            int_val = Fraction(1, i) - Fraction(1, i + 1)
            assert Fraction(1, (i + 1) ** 2) <= int_val <= Fraction(1, i * i)
        s = basel_series(1, n)
        # Telescoped bound: 1 - 1/n <= s <= 2 - 1/(n-1) < 2
        assert Fraction(1) - Fraction(1, n) <= s <= Fraction(2) - Fraction(1, n - 1) < Fraction(2)
        integral_checks += 1

    # Cauchy tail bound sum_{i=m+1}^{n-1} 1/i^2 <= 1/m - 1/(n-1)
    tail_checks = 0
    for m in range(2, 20):
        for n in range(m + 2, 40):
            tail = basel_series(m + 1, n)
            assert tail <= Fraction(1, m) - Fraction(1, n - 1)
            tail_checks += 1

    # Exact odd-even splitting identity: basel_odds(1, n) + (1/4)*basel_series(1, n) == basel_series(1, 2n-1)
    split_checks = 0
    for n in range(1, 61):
        lhs = basel_odds(1, n) + Fraction(1, 4) * basel_series(1, n)
        rhs = basel_series(1, 2 * n - 1)
        assert lhs == rhs
        split_checks += 1

    # Algebraic Taylor inequality: (1 - x^2/6)^2 * (1 + x^2) - 1 == x^2 * (3 - x^2) * (8 - x^2) / 36
    taylor_checks = 0
    for x in [Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(11, 7)]:
        u = x * x
        assert u < 3  # includes pi/2 < 11/7 since (11/7)^2 = 121/49 < 3 = 147/49!
        lhs_diff = ((1 - u / 6) ** 2) * (1 + u) - 1
        rhs_diff = (u * (3 - u) * (8 - u)) / 36
        assert lhs_diff == rhs_diff > 0
        taylor_checks += 1

    # Archimedes pi interval [3 + 10/71, 3 + 1/7] squeeze check on Sec. sec:subtleties bounds
    pi_lo = Fraction(223, 71)
    pi_hi = Fraction(22, 7)
    assert (pi_hi / 2) ** 2 < 3  # certifies (pi/2)^2 < 3 in ACL2(r)
    # Odd Basel squeeze for n = 5 (2^4 = 16 terms): verified against pi_lo^2/8 - pi_hi^2/2^8 and pi_hi^2/8
    s_odd_n5 = basel_odds(1, 1 + 2 ** 4)
    lo_bound = (pi_lo ** 2) / 8 - (pi_hi ** 2) / (2 ** 8)
    hi_bound = (pi_hi ** 2) / 8
    assert lo_bound <= s_odd_n5 <= hi_bound

    return {
        "integral_gross_checks": integral_checks,
        "cauchy_tail_checks": tail_checks,
        "odd_even_split_checks": split_checks,
        "taylor_bound_checks": taylor_checks,
    }


def main() -> None:
    lighthouse = verify_lighthouse_key_lemma()
    series = verify_series_bounds_and_split()

    cert = {
        "arxiv": "2612.05734",
        "title": "An Alternative Proof in ACL2(r) of Euler's Solution to the Basel Problem",
        "lighthouse_key_lemma": lighthouse,
        "series_and_taylor_bounds": series,
        "overall": "ALL PASS",
    }

    out_path = Path(__file__).with_name("cert_lighthouse_basel.json")
    raw_bytes = (json.dumps(cert, indent=2, sort_keys=True) + "\n").encode("utf-8")
    out_path.write_bytes(raw_bytes)
    digest = hashlib.sha256(raw_bytes).hexdigest()

    print(f"LIGHTHOUSE={json.dumps(lighthouse, sort_keys=True)}")
    print(f"SERIES={json.dumps(series, sort_keys=True)}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
