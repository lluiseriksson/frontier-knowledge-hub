"""Pure-stdlib zero-float rational verifier for arXiv:2612.04999 (Cycle #371).

Paper: Optimal Sobolev Trace Inequalities on Manifolds with Boundary
       (arXiv:2612.04999, math.FA).

Verifies all exact rational & quadratic-surd threshold classifications in
Theorem integrated:main, Propositions necessary:upper-bounds,
integrated:uncut-negative, integrated:q-obstruction, opt:prop:cutcounter,
and blow-up parameter conversions (ZERO floats!):
  1. Complete piecewise optimality curve Theta(n,p) across n = 2 and n = 3..12:
     continuous transition intersections, quadratic threshold (1+sqrt(4n-3))/2,
     collapse of intermediate regime strictly at n = 3 ((1+sqrt(9))/2 = 2 = (3+1)/2),
     and strict exclusion theta < p at p = (n+1)/2 iff n >= 4 (alpha=1 != p-1).
  2. Exact parameter conversions (eqs. v6:parameter-conversion,
     v6:plane-conversion): q <= p/(p-1) <-> p <= 2 - 1/n,
     alpha >= p - 1 <-> p <= (1 + sqrt(4n-3))/2, alpha >= 1 <-> p <= (n+1)/2.
  3. Energy-deficit exact rational coefficient (Case 1, L996):
     (1/2)*(p - 2 + (n + alpha - 2)/(alpha - 1)) == (p-1)*(n-p)/(n + 1 - 2*p) > 0.
  4. Truncated bubble (u_lambda - h_lambda)_+ critical exponent
     (Prop. opt:prop:cutcounter, L1206 & L1230): boundary L^p scaling
     alpha + (p - 1 - alpha)*(alpha - 1)/alpha == p - (p - 1)/alpha and
     Theta = p*alpha/(p*alpha - (p-1)) == p*(n-p)/(p*(n-p) - (p-1)^2),
     plus (q-p)*(n-p)/p == p - 1 and alpha*q == n + alpha.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path
from typing import Dict


def leq_quad_threshold(p: Fraction, n: int, strict: bool = False) -> bool:
    """Compare rational p > 1 against (1 + sqrt(4n-3)) / 2 without floats.

    For p > 1/2: p <= (1 + sqrt(4n-3))/2 iff 2p - 1 <= sqrt(4n-3) iff (2p-1)^2 <= 4n-3
    (equivalent to p^2 - p - (n - 1) <= 0).
    """
    assert p > Fraction(1, 2)
    lhs = (2 * p - 1) ** 2
    rhs = 4 * n - 3
    return (lhs < rhs) if strict else (lhs <= rhs)


def eval_theta_exact(n: int, p: Fraction) -> Fraction:
    """Exact rational evaluation of piecewise Theta(n, p) from Theorem integrated:main."""
    assert n >= 2 and Fraction(1) < p < Fraction(n)
    q = p * (n - 1) / (n - p)
    if n == 2:
        # p <= sqrt(2) iff p^2 <= 2
        if p * p <= 2:
            return q
        # sqrt(2) < p < (1+sqrt(5))/2 iff p^2 > 2 and p^2 - p - 1 < 0
        if p * p - p - 1 < 0:
            return Fraction(1) / (p - 1)
        return p
    # n >= 3
    if p <= Fraction(2) - Fraction(1, n):
        return q
    if leq_quad_threshold(p, n, strict=True):
        return p / (p - 1)
    if p <= Fraction(n + 1, 2):
        return (p * (n - p)) / (p * (n - p) - (p - 1) ** 2)
    return p


def verify_threshold_conversions_and_continuity() -> Dict[str, int]:
    """Verify eqs. (v6:parameter-conversion), (v6:plane-conversion), and continuity."""
    conv_checks = 0
    for n in range(2, 13):
        # Generate dense rational sample p in (1, n), including exact breakpoints 2-1/n, (n+1)/2
        pts = {
            Fraction(n * k + m, n)
            for k in range(1, n)
            for m in range(1, n)
        }
        pts.add(Fraction(2) - Fraction(1, n))
        pts.add(Fraction(n + 1, 2))
        if n == 3:
            pts.add(Fraction(2))  # (1+sqrt(9))/2 = 2
        pts = {p for p in pts if Fraction(1) < p < Fraction(n)}

        for p in sorted(pts):
            q = p * (n - 1) / (n - p)
            alpha = (n - p) / (p - 1)
            # 1. alpha * q == n + alpha and (q - p)*(n - p)/p == p - 1
            assert alpha * q == Fraction(n) + alpha
            assert (q - p) * (n - p) / p == p - 1

            # 2. q <= p/(p-1) iff p <= 2 - 1/n
            assert (q <= p / (p - 1)) == (p <= Fraction(2) - Fraction(1, n))

            # 3. alpha >= p - 1 iff p <= (1 + sqrt(4n-3)) / 2
            assert (alpha >= p - 1) == leq_quad_threshold(p, n, strict=False)

            # 4. alpha >= 1 iff p <= (n + 1) / 2
            assert (alpha >= 1) == (p <= Fraction(n + 1, 2))

            # 5. Evaluate Theta(n,p) and check global upper/lower invariants
            theta = eval_theta_exact(n, p)
            assert Fraction(1) < theta <= q
            # For n == 2, verify q <= 1/(p-1) iff p^2 <= 2
            if n == 2:
                assert (q <= Fraction(1) / (p - 1)) == (p * p <= 2)
                if (p * p <= 2):
                    assert theta == q
            else:
                # For p <= (1+sqrt(4n-3))/2, Theta(n,p) == min(q, p/(p-1))
                if leq_quad_threshold(p, n, strict=False):
                    assert theta == min(q, p / (p - 1))
                # At cutoff p = (n+1)/2: if n == 3 -> p = 2 => (2*(3-2))/(2 - 1) = 2 = p!
                # If n >= 4 -> alpha = 1 != p - 1, formula (p*(n-p))/(p*(n-p)-(p-1)^2) equals p!
                if p == Fraction(n + 1, 2):
                    assert theta == p
                    assert alpha == 1
                    assert (alpha == p - 1) == (n == 3)
            conv_checks += 1

    # Verify strict quadratic threshold gap (1 + sqrt(4n-3))/2 < (n+1)/2 iff n >= 4:
    # (1+sqrt(4n-3))/2 < (n+1)/2 iff 4n - 3 < n^2 iff (n - 1)(n - 3)? Wait: n^2 - 4n + 3 = (n-1)(n-3) > 0!
    gap_checks = 0
    for n in range(3, 25):
        diff = n * n - (4 * n - 3)
        assert diff == (n - 1) * (n - 3)
        assert (diff > 0) == (n >= 4)
        gap_checks += 1

    return {"conversion_grid_checks": conv_checks, "cutoff_gap_checks": gap_checks}


def verify_deficit_and_cutcounter_exponents() -> Dict[str, int]:
    """Verify Case 1 deficit formula (L996) and truncated bubble exponents (Prop. opt:prop:cutcounter)."""
    deficit_checks = 0
    cut_checks = 0

    for n in range(2, 12):
        for denom in range(2, 6):
            for num in range(denom + 1, n * denom):
                p = Fraction(num, denom)
                alpha = (n - p) / (p - 1)
                if p < Fraction(n + 1, 2):
                    # alpha > 1: check (1/2)*(p - 2 + (n + alpha - 2)/(alpha - 1)) == (p-1)*(n-p)/(n + 1 - 2*p)
                    assert alpha > 1
                    lhs = Fraction(1, 2) * (p - 2 + (n + alpha - 2) / (alpha - 1))
                    rhs = ((p - 1) * (n - p)) / (n + 1 - 2 * p)
                    assert lhs == rhs > 0
                    deficit_checks += 1

                if n >= 4 and (not leq_quad_threshold(p, n, strict=False)) and p < Fraction(n + 1, 2):
                    # Regime 3: 1 < alpha < p - 1
                    assert Fraction(1) < alpha < p - 1
                    # Boundary L^p exponent on w_lambda:
                    lp_exp = alpha + (p - 1 - alpha) * ((alpha - 1) / alpha)
                    assert lp_exp == p - (p - 1) / alpha
                    assert lp_exp > 0
                    # Optimal theta where 1 - (theta/p)*lp_exp == 0:
                    theta_opt = p / lp_exp
                    assert theta_opt == (p * alpha) / (p * alpha - (p - 1))
                    assert theta_opt == (p * (n - p)) / (p * (n - p) - (p - 1) ** 2)
                    # Verify cutcounter sharpens uncut (p/alpha) down into (p/(p-1), p/alpha) < p:
                    assert p / (p - 1) < theta_opt < p / alpha < p
                    cut_checks += 1

    return {"deficit_coeff_checks": deficit_checks, "cutcounter_exponent_checks": cut_checks}


def verify_regime_continuity_points() -> Dict[str, int]:
    """Verify continuous gluing at every rational/quadratic transition point."""
    # Transition 1: p = 2 - 1/n: q(p) == p/(p-1) == 2*n - 1
    tr1_checks = 0
    for n in range(3, 25):
        p = Fraction(2 * n - 1, n)
        q = p * (n - 1) / (n - p)
        alt = p / (p - 1)
        assert q == alt == Fraction(2 * n - 1, n - 1)
        tr1_checks += 1

    # Transition 2 (rationalized): at (p - 1)^2 = n - p, p/(p-1) == p(n-p)/(p(n-p)-(p-1)^2)
    # Test integer solutions where 4n - 3 = k^2 is an odd square => n = (k^2 + 3)/4, p = (1 + k)/2!
    tr2_checks = 0
    for k in range(3, 21, 2):
        n = (k * k + 3) // 4
        p = Fraction(1 + k, 2)
        if p < Fraction(n):
            val1 = p / (p - 1)
            val2 = (p * (n - p)) / (p * (n - p) - (p - 1) ** 2)
            assert (p - 1) ** 2 == Fraction(n) - p
            assert val1 == val2
            tr2_checks += 1

    # Transition 3: p = (n + 1)/2: p*(n-p)/(p*(n-p) - (p-1)^2) == p
    tr3_checks = 0
    for n in range(3, 25):
        p = Fraction(n + 1, 2)
        val = (p * (n - p)) / (p * (n - p) - (p - 1) ** 2)
        assert val == p
        tr3_checks += 1

    return {
        "transition_1_checks": tr1_checks,
        "transition_2_odd_square_checks": tr2_checks,
        "transition_3_checks": tr3_checks,
    }


def main() -> None:
    conv = verify_threshold_conversions_and_continuity()
    defs = verify_deficit_and_cutcounter_exponents()
    cont = verify_regime_continuity_points()

    cert = {
        "arxiv": "2612.04999",
        "title": "Optimal Sobolev Trace Inequalities on Manifolds with Boundary",
        "conversions_and_thresholds": conv,
        "deficit_and_cutcounter_exponents": defs,
        "regime_continuity": cont,
        "overall": "ALL PASS",
    }

    out_path = Path(__file__).with_name("cert_sobolev_trace_thresholds.json")
    raw_bytes = (json.dumps(cert, indent=2, sort_keys=True) + "\n").encode("utf-8")
    out_path.write_bytes(raw_bytes)
    digest = hashlib.sha256(raw_bytes).hexdigest()

    print(f"CONVERSIONS={json.dumps(conv, sort_keys=True)}")
    print(f"DEFICITS={json.dumps(defs, sort_keys=True)}")
    print(f"CONTINUITY={json.dumps(cont, sort_keys=True)}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
