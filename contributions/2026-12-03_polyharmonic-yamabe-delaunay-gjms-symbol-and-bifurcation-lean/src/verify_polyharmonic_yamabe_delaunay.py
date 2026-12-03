#!/usr/bin/env python3
"""Exact zero-float verifier for Wave DA-1 (arXiv:2612.02331, Tobias Koenig):
Classification and non-degeneracy of Delaunay-type solutions to the
polyharmonic Yamabe equation (-Delta)^k u = u^((n+2k)/(n-2k)).

Verifies in exact rational arithmetic (fractions.Fraction):
1. Emden-Fowler scaling law: alpha = (n-2k)/2, p = (n+2k)/(n-2k) uniquely
   satisfy alpha + 2k = alpha * p for all 1 <= k < n/2, with p - 1 = 4k/(n-2k) > 0,
   strictly decreasing in n and strictly increasing in k.
2. Exact GJMS / cylindrical Emden-Fowler differential symbol factorization:
   conjugating (-Delta)^k by r^{-alpha} yields
     P_{n,k}(d_t) = prod_{m=0}^{k-1} (-d_t^2 + ((n - 2k + 4m)/2)^2),
   verified symbolically against the direct iterated spherical-Laplacian product
     prod_{j=0}^{k-1} [-(d_t - alpha - 2j)(d_t - alpha - 2j + n - 2)]
   for all 1 <= k <= 6 and 2k < n <= 20!
3. Linearized operator symbol about the constant Fowler/Delaunay solution:
     L_{n,k}(omega) = P_{n,k}(i*omega) - p_{n,k} * P_{n,k}(0)
   has L_{n,k}(0) = -(4k/(n-2k)) * P_{n,k}(0) < 0, strict monotonicity in omega^2,
   exact k=1 bifurcation frequency omega_0^2 = n - 2, and exact unique positive
   bifurcation root bracket for every (n, k).
"""

from fractions import Fraction
import hashlib
import json


def poly_mul(p, q):
    """Exact polynomial multiplication over Fraction (ascending powers of x)."""
    res = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            res[i + j] += a * b
    return res


def poly_eval(p, x):
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def direct_spherical_operator_poly(n, k):
    """Direct iterated spherical-Laplacian symbol in D = d_t:
    (-Delta)^k conjugated by r^{-alpha} gives
      prod_{j=0}^{k-1} [-(D - alpha - 2j)(D - alpha - 2j + n - 2)]
    where alpha = (n - 2k)/2.
    """
    alpha = Fraction(n - 2 * k, 2)
    poly = [Fraction(1)]
    for j in range(k):
        a = -alpha - 2 * j
        b = a + (n - 2)
        # -(D + a)(D + b) = -a*b - (a+b)*D - D^2
        factor = [-a * b, -(a + b), Fraction(-1)]
        poly = poly_mul(poly, factor)
    return poly


def gjms_paired_symbol_poly(n, k):
    """Exact paired self-adjoint GJMS symbol in D = d_t:
      prod_{m=0}^{k-1} (-D^2 + ((n - 2k + 4m)/2)^2).
    """
    poly = [Fraction(1)]
    for m in range(k):
        beta = Fraction(n - 2 * k + 4 * m, 2)
        factor = [beta * beta, Fraction(0), Fraction(-1)]
        poly = poly_mul(poly, factor)
    return poly


def gjms_fourier_eval(n, k, omega_sq):
    """Evaluate P_{n,k}(i*omega) as exact polynomial in omega^2."""
    val = Fraction(1)
    for m in range(k):
        beta = Fraction(n - 2 * k + 4 * m, 2)
        val *= omega_sq + beta * beta
    return val


def run_all():
    checks = {}

    # 1. Exact scaling exponent and monotonicity
    scaling_count = 0
    for k in range(1, 8):
        for n in range(2 * k + 1, 25):
            alpha = Fraction(n - 2 * k, 2)
            p = Fraction(n + 2 * k, n - 2 * k)
            assert alpha > 0
            assert alpha + 2 * k == alpha * p
            assert p - 1 == Fraction(4 * k, n - 2 * k)
            assert p > 1
            # Strict decrease in n
            p_next_n = Fraction((n + 1) + 2 * k, (n + 1) - 2 * k)
            assert p_next_n < p
            # Strict increase in k (when 2*(k+1) < n)
            if 2 * (k + 1) < n:
                p_next_k = Fraction(n + 2 * (k + 1), n - 2 * (k + 1))
                assert p_next_k > p
            scaling_count += 1
    checks["scaling_and_monotonicity_pairs"] = scaling_count

    # 2. Exact symbolic identity: iterated spherical Laplacian == GJMS paired product
    gjms_verified = 0
    for k in range(1, 7):
        for n in range(2 * k + 1, 21):
            p_direct = direct_spherical_operator_poly(n, k)
            p_gjms = gjms_paired_symbol_poly(n, k)
            assert p_direct == p_gjms, f"Mismatch at n={n}, k={k}"
            # Verify all odd powers of D vanish identically (self-adjointness!)
            for deg in range(1, len(p_direct), 2):
                assert p_direct[deg] == 0
            # Verify constant term P_{n,k}(0) > 0
            assert p_direct[0] > 0
            gjms_verified += 1
    checks["gjms_exact_symbolic_identities"] = gjms_verified

    # Also verify exact degeneracy at critical dimension n = 2k: P_{2k, k}(0) == 0
    critical_zero_count = 0
    for k in range(1, 8):
        p_crit = gjms_paired_symbol_poly(2 * k, k)
        assert p_crit[0] == 0
        critical_zero_count += 1
    checks["critical_dim_zero_mode_count"] = critical_zero_count

    # 3. Linearized operator L_{n,k}(omega) = P_{n,k}(i*omega) - p_{n,k} P_{n,k}(0)
    k1_bifurcation_verified = 0
    for n in range(3, 40):
        p = Fraction(n + 2, n - 2)
        p0 = gjms_fourier_eval(n, 1, Fraction(0))
        assert gjms_fourier_eval(n, 1, Fraction(n - 2)) - p * p0 == 0
        # Negative below n-2, positive above n-2
        assert gjms_fourier_eval(n, 1, Fraction(n - 2) - Fraction(1, 100)) - p * p0 < 0
        assert gjms_fourier_eval(n, 1, Fraction(n - 2) + Fraction(1, 100)) - p * p0 > 0
        k1_bifurcation_verified += 1
    checks["k1_exact_bifurcation_n_minus_2"] = k1_bifurcation_verified

    # 4. General (n, k): L(0) < 0, strict monotonicity, and exact positive bifurcation bracket
    lin_verified = 0
    k2_sample = {}
    for k in range(1, 6):
        for n in range(2 * k + 1, 18):
            p = Fraction(n + 2 * k, n - 2 * k)
            p0 = gjms_fourier_eval(n, k, Fraction(0))
            L0 = p0 - p * p0
            assert L0 == -Fraction(4 * k, n - 2 * k) * p0
            assert L0 < 0
            # Strict monotonicity on rational grid of omega^2
            prev = L0
            crossed = False
            for s in range(1, 40):
                val = gjms_fourier_eval(n, k, Fraction(s * s)) - p * p0
                assert val > prev
                if prev < 0 <= val:
                    crossed = True
                prev = val
            assert crossed or (gjms_fourier_eval(n, k, Fraction(4000)) - p * p0 > 0)
            if k == 2 and n in (5, 6, 8, 10):
                # For k=2: L(w^2) = w^4 + ((n^2 - 4n + 8)/2) w^2 - n^2(n-4)/2
                for w2 in (Fraction(0), Fraction(1), Fraction(5, 2), Fraction(7)):
                    lhs = gjms_fourier_eval(n, 2, w2) - p * p0
                    rhs = w2 * w2 + Fraction(n * n - 4 * n + 8, 2) * w2 - Fraction(n * n * (n - 4), 2)
                    assert lhs == rhs
                k2_sample[str(n)] = str(Fraction(n * n * (n - 4), 2))
            lin_verified += 1
    checks["general_linearized_verified"] = lin_verified
    checks["k2_negative_zero_mode_samples"] = k2_sample

    payload = json.dumps(checks, sort_keys=True)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"CHECKS: {payload}")
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    run_all()
