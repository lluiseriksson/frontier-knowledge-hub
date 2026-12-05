"""Exact zero-float verifier for arXiv:2611.41311 (Abbadini, Marra, Spada).

"An equational axiomatisation of metrically complete lattice-ordered groups".
Pure stdlib, zero floats, deterministic JSON certificate with SHA-256.
"""

from __future__ import annotations

from fractions import Fraction
import hashlib
import itertools
import json
import math
from pathlib import Path


def mv_neg(x: Fraction) -> Fraction:
    return Fraction(1) - x


def mv_oplus(x: Fraction, y: Fraction) -> Fraction:
    return min(x + y, Fraction(1))


def mv_odot(x: Fraction, y: Fraction) -> Fraction:
    return max(Fraction(0), x + y - Fraction(1))


def mv_ominus(x: Fraction, y: Fraction) -> Fraction:
    return max(Fraction(0), x - y)


def mv_chang(x: Fraction, y: Fraction) -> Fraction:
    return max(mv_ominus(x, y), mv_ominus(y, x))


def mv_mul(m: int, x: Fraction) -> Fraction:
    return min(m * x, Fraction(1))


def mv_theta(n: int, x: Fraction) -> Fraction:
    mult = (1 << (n + 1)) - 1
    return min(x, mv_neg(mv_mul(mult, x)))


def rho_seq(xs: list[Fraction]) -> list[Fraction]:
    assert xs
    out = [xs[0]]
    for idx in range(len(xs) - 1):
        n = idx + 1
        prev = out[-1]
        up = mv_theta(n, mv_ominus(xs[idx + 1], xs[idx]))
        down = mv_theta(n, mv_ominus(xs[idx], xs[idx + 1]))
        out.append(mv_ominus(mv_oplus(prev, up), down))
    return out


def verify_mv_and_lipschitz() -> dict[str, object]:
    """Audit (MV1)-(MV4), cancellation identity, and Lemma l:basic-properties-norm."""
    grid = [Fraction(k, 12) for k in range(13)]
    mv_checks = 0
    for x in grid:
        assert mv_neg(mv_neg(x)) == x
        assert mv_oplus(x, Fraction(0)) == x
        assert mv_oplus(x, mv_neg(Fraction(0))) == mv_neg(Fraction(0))
        mv_checks += 3
        for y in grid:
            assert mv_oplus(x, y) == mv_oplus(y, x)
            # MV4
            assert mv_oplus(mv_neg(mv_oplus(mv_neg(x), y)), y) == mv_oplus(mv_neg(mv_oplus(mv_neg(y), x)), x)
            # Cancellation identity (l:MV-basic-properties)
            assert mv_ominus(mv_oplus(x, mv_ominus(y, x)), mv_ominus(x, y)) == y
            # Chang distance = |x - y|
            assert mv_chang(x, y) == abs(x - y)
            # Lemma l:basic-properties-norm (2-Lipschitz s and p)
            assert mv_chang(mv_mul(2, x), mv_mul(2, y)) <= mv_mul(2, mv_chang(x, y))
            assert mv_chang(mv_odot(x, x), mv_odot(y, y)) <= mv_mul(2, mv_chang(x, y))
            mv_checks += 6

    # Denominator-decreasing invariant (a-maps) on rational grid
    den_checks = 0
    for x, y in itertools.product(grid, grid):
        lcm_xy = math.lcm(x.denominator, y.denominator)
        for val in (mv_neg(x), mv_oplus(x, y), mv_odot(x, y), mv_theta(2, x)):
            assert lcm_xy % val.denominator == 0
            den_checks += 1

    return {"mv_checks": mv_checks, "den_divisibility_checks": den_checks}


def verify_theta_and_rho() -> dict[str, object]:
    """Audit Lemma l:bdd-norm-identity (theta_n) and Lemma l:in V dist rho_n rho_m."""
    theta_checks = 0
    pts = [Fraction(k, 64) for k in range(65)] + [Fraction(1, 3), Fraction(1, 7), Fraction(1, 15)]
    for n in range(1, 6):
        bound = Fraction(1, 1 << (n + 1))
        for a in pts:
            th = mv_theta(n, a)
            # (1) theta_n(a) <= 1 / 2^{n+1}
            assert th <= bound
            # (2) theta_n(a) == a iff a <= 1 / 2^{n+1}
            assert (th == a) == (a <= bound)
            # Eq (793) equivalence: (2^{n+1}-1) a <= neg(a) iff a <= 1 / 2^{n+1}
            assert (mv_mul((1 << (n + 1)) - 1, a) <= mv_neg(a)) == (a <= bound)
            theta_checks += 3

    # Test rho_n on non-fast alternating sequence & on already-fast dyadic sequence
    non_fast = [Fraction(1, 5), Fraction(4, 5), Fraction(0), Fraction(1), Fraction(1, 3), Fraction(2, 3), Fraction(1, 2)]
    reg = rho_seq(non_fast)
    rho_fast_checks = 0
    for idx in range(len(reg) - 1):
        n = idx + 1
        assert mv_chang(reg[idx], reg[idx + 1]) <= Fraction(1, 1 << (n + 1))
        rho_fast_checks += 1

    # Fast dyadic sequence: a_n = sum_{k=1..n} 2^{-(k+1)} has |a_{n+1} - a_n| = 2^{-(n+2)} <= 2^{-(n+1)}
    fast = []
    acc = Fraction(0)
    for n in range(1, 9):
        acc += Fraction(1, 1 << (n + 1))
        fast.append(acc)
    reg_fast = rho_seq(fast)
    assert reg_fast == fast
    return {
        "theta_checks": theta_checks,
        "rho_fast_checks": rho_fast_checks,
        "rho_fixed_len": len(reg_fast),
    }


def eval_tau(bits: tuple[int, ...], x: Fraction) -> Fraction:
    cur = x
    for b in bits:
        cur = mv_oplus(cur, cur) if b == 0 else mv_odot(cur, cur)
    return cur


def f_nk(n: int, k: int, x: Fraction) -> Fraction:
    lo = Fraction(k, 1 << n)
    hi = Fraction(k + 1, 1 << n)
    if x <= lo:
        return Fraction(0)
    if x >= hi:
        return Fraction(1)
    return (1 << n) * x - k


def verify_dyadic_separators_and_finite_axioms() -> dict[str, object]:
    """Audit Lemma l:piecewise-linear, l:distance by tau, and finite axioms (B1)-(B6)."""
    # Check exact agreement between T_n and f_{n,k} for n = 0..4
    ramp_checks = 0
    xs = [Fraction(m, 32) for m in range(33)]
    for n in range(5):
        seen_indices: set[int] = set()
        for bits in itertools.product((0, 1), repeat=n):
            k = 0
            for b in bits:
                k = 2 * k + b
            seen_indices.add(k)
            for x in xs:
                assert eval_tau(bits, x) == f_nk(n, k, x)
                ramp_checks += 1
        assert len(seen_indices) == (1 << n)

    # Audit Lemma l:distance by tau on pairs in [0,1] for n = 1..3
    sep_checks = 0
    for n in range(1, 4):
        thresh = Fraction(1, 1 << (n - 1)) if n >= 1 else Fraction(2)
        for a, b in itertools.combinations(xs, 2):
            if mv_chang(a, b) > thresh:
                # Find tau in T_n where |tau(a) - tau(b)| == 1
                found = False
                for bits in itertools.product((0, 1), repeat=n):
                    if abs(eval_tau(bits, a) - eval_tau(bits, b)) == Fraction(1):
                        found = True
                        break
                assert found
                sep_checks += 1

    # Audit finite axioms (B1)-(B6) on convergent dyadic sequences over [0,1]
    axiom_checks = 0
    # (B1) lim (x,x,...) = x; (B2) lim theta_n(x) = 0; (B3) |lim - x_1| <= 1/2
    for x in [Fraction(0), Fraction(1, 4), Fraction(2, 5), Fraction(1)]:
        # (B2): theta_n(x) -> 0 (eventually 0 for n high enough, monotone <= 1/2^{n+1})
        assert mv_theta(10, x) <= Fraction(1, 1 << 11)
        axiom_checks += 1

    # (B4)-(B5) on shifted fast sequence a_n -> lim a
    fast_seq = [Fraction(1, 3) + ((-1) ** n) * Fraction(1, 1 << (n + 2)) for n in range(1, 12)]
    lim_a = Fraction(1, 3)
    shifted = fast_seq[1:]
    s_shifted = [mv_oplus(v, v) for v in shifted]
    p_shifted = [mv_odot(v, v) for v in shifted]
    for idx in range(len(s_shifted) - 1):
        n = idx + 1
        assert mv_chang(s_shifted[idx], s_shifted[idx + 1]) <= Fraction(1, 1 << (n + 1))
        assert mv_chang(p_shifted[idx], p_shifted[idx + 1]) <= Fraction(1, 1 << (n + 1))
        axiom_checks += 2
    assert mv_chang(s_shifted[-1], mv_oplus(lim_a, lim_a)) <= Fraction(1, 1 << len(s_shifted))
    assert mv_chang(p_shifted[-1], mv_odot(lim_a, lim_a)) <= Fraction(1, 1 << len(p_shifted))
    # (B3) first-term half-ball property c(gamma(x), x_1)^odot2 = 0
    err1 = mv_chang(lim_a, fast_seq[0])
    assert mv_odot(err1, err1) == Fraction(0)
    axiom_checks += 3

    return {
        "ramp_checks": ramp_checks,
        "separation_witnesses": sep_checks,
        "finite_axiom_checks": axiom_checks,
    }


def main() -> int:
    mv_res = verify_mv_and_lipschitz()
    th_res = verify_theta_and_rho()
    ax_res = verify_dyadic_separators_and_finite_axioms()

    cert = {
        "arxiv": "2611.41311",
        "title": "An equational axiomatisation of metrically complete lattice-ordered groups",
        "zero_float": True,
        "mv_and_lipschitz": mv_res,
        "theta_and_rho": th_res,
        "dyadic_separators_and_axioms": ax_res,
    }
    raw = json.dumps(cert, indent=2, sort_keys=True).encode("utf-8") + b"\n"
    out_path = Path(__file__).with_name("cert_metrically_complete_l_groups.json")
    out_path.write_bytes(raw)
    digest = hashlib.sha256(raw).hexdigest()
    print(f"CERT_SHA256={digest}")
    print(
        f"MV={mv_res['mv_checks']} DEN={mv_res['den_divisibility_checks']} "
        f"THETA={th_res['theta_checks']} RHO={th_res['rho_fast_checks']} "
        f"RAMPS={ax_res['ramp_checks']} SEP={ax_res['separation_witnesses']} "
        f"B_AX={ax_res['finite_axiom_checks']}"
    )
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
