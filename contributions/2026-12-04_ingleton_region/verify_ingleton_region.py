"""Exact zero-float symbolic prime-log entropy verifier for arXiv:2612.04559."""

from __future__ import annotations

import hashlib
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent


def factorize_int(n: int) -> dict[int, int]:
    fac: dict[int, int] = {}
    d = 2
    rem = n
    while d * d <= rem:
        while rem % d == 0:
            fac[d] = fac.get(d, 0) + 1
            rem //= d
        d += 1
    if rem > 1:
        fac[rem] = fac.get(rem, 0) + 1
    return fac


def sym_log(q: Fraction) -> dict[int, Fraction]:
    """Represent log(p/d) identically as sum c_ell * log(ell) over primes ell."""
    assert q > 0
    out: dict[int, Fraction] = {}
    for p, e in factorize_int(q.numerator).items():
        out[p] = out.get(p, Fraction(0)) + e
    for p, e in factorize_int(q.denominator).items():
        out[p] = out.get(p, Fraction(0)) - e
    return {k: v for k, v in out.items() if v != 0}


def sym_ent(p: Fraction) -> dict[int, Fraction]:
    """[[p]] = -p * log(p) as an exact prime-log vector."""
    if p == 0:
        return {}
    return {ell: -p * c for ell, c in sym_log(p).items() if -p * c != 0}


def add_logs(*terms: tuple[Fraction | int, dict[int, Fraction]]) -> dict[int, Fraction]:
    acc: dict[int, Fraction] = defaultdict(Fraction)
    for mult, vec in terms:
        m = Fraction(mult)
        for ell, c in vec.items():
            acc[ell] += m * c
    return {ell: v for ell, v in acc.items() if v != 0}


def H_marginal(table: dict[tuple[int, ...], Fraction], cols: tuple[int, ...]) -> dict[int, Fraction]:
    marg: dict[tuple[int, ...], Fraction] = defaultdict(Fraction)
    for k, prob in table.items():
        if prob != 0:
            marg[tuple(k[c] for c in cols)] += prob
    return add_logs(*[(Fraction(1), sym_ent(p)) for p in marg.values()])


def I_pair(table: dict[tuple[int, ...], Fraction], col_x: tuple[int, ...], col_y: tuple[int, ...]) -> dict[int, Fraction]:
    return add_logs(
        (1, H_marginal(table, col_x)),
        (1, H_marginal(table, col_y)),
        (-1, H_marginal(table, col_x + col_y)),
    )


def I_cond(table: dict[tuple[int, ...], Fraction], col_a: tuple[int, ...], col_b: tuple[int, ...], col_c: tuple[int, ...]) -> dict[int, Fraction]:
    return add_logs(
        (1, H_marginal(table, col_a + col_c)),
        (1, H_marginal(table, col_b + col_c)),
        (-1, H_marginal(table, col_c)),
        (-1, H_marginal(table, col_a + col_b + col_c)),
    )


def bin_h(p: Fraction) -> dict[int, Fraction]:
    return add_logs((1, sym_ent(p)), (1, sym_ent(Fraction(1) - p)))


def verify_ringing_bells() -> dict[str, object]:
    """Verify eq:ing ringing-bells counterexample has I(a,b|c)=I(a,b|d)=I(c,d)=0, sq<0."""
    table: dict[tuple[int, ...], Fraction] = {}
    for c in (0, 1):
        for d in (0, 1):
            a, b = min(c, d), max(c, d)
            table[(a, b, c, d)] = table.get((a, b, c, d), Fraction(0)) + Fraction(1, 4)
    assert I_cond(table, (0,), (1,), (2,)) == {}
    assert I_cond(table, (0,), (1,), (3,)) == {}
    assert I_pair(table, (2,), (3,)) == {}
    i_ab = I_pair(table, (0,), (1,))
    # Direct entropy Ingleton equals -I(a,b)
    ing_direct = add_logs(
        (-1, H_marginal(table, (0,))),
        (-1, H_marginal(table, (1,))),
        (-1, H_marginal(table, (0, 1, 2))),
        (-1, H_marginal(table, (0, 1, 3))),
        (-1, H_marginal(table, (2, 3))),
        (1, H_marginal(table, (0, 1))),
        (1, H_marginal(table, (0, 2))),
        (1, H_marginal(table, (0, 3))),
        (1, H_marginal(table, (1, 2))),
        (1, H_marginal(table, (1, 3))),
    )
    assert ing_direct == add_logs((-1, i_ab))
    assert ing_direct == {2: Fraction(-5, 2), 3: Fraction(3, 2)}  # -1/2 log(32/27) < 0 since 32 > 27
    assert 2**5 > 3**3
    return {"ringing_bells_ingleton_prime_logs": {str(k): str(v) for k, v in ing_direct.items()}}


def verify_necklace_family_and_n4_optimum() -> dict[str, object]:
    """Verify full (a,b,c,d) table for n=4, 6 necklaces, eq:1--eq:6, and n=4 score log(4/5)."""
    configs = [
        (4, [Fraction(1, 10), Fraction(1, 40)]),  # Exact optimizer x0=4/5, x1=1/5 -> p0=1/10, p1=1/40
        (4, [Fraction(1, 16), Fraction(1, 16)]),  # Uniform test
        (6, [Fraction(1, 24), Fraction(1, 36), Fraction(1, 72)]),  # k=3 odd parity check
    ]
    n4_score = None
    for idx, (n, p_list) in enumerate(configs):
        k = n // 2
        assert sum(p_list) == Fraction(1, 2 * n)
        table: dict[tuple[int, ...], Fraction] = {}
        for a in range(n):
            for b in (a, (a + 1) % n):
                if a == b:
                    for i in range(k):
                        if 2 * i < k:
                            c, d = (a + i) % n, (b - i) % n
                            table[(a, b, c, d)] = table.get((a, b, c, d), Fraction(0)) + p_list[2 * i]
                        if 2 * i + 1 < k:
                            c, d = (a - 1 - i) % n, (b + 1 + i) % n
                            table[(a, b, c, d)] = table.get((a, b, c, d), Fraction(0)) + p_list[2 * i + 1]
                else:
                    for i in range(k):
                        if 2 * i < k:
                            c, d = (a - i) % n, (b + i) % n
                            table[(a, b, c, d)] = table.get((a, b, c, d), Fraction(0)) + p_list[2 * i]
                        if 2 * i + 1 < k:
                            c, d = (a + 1 + i) % n, (b - 1 - i) % n
                            table[(a, b, c, d)] = table.get((a, b, c, d), Fraction(0)) + p_list[2 * i + 1]
        assert sum(table.values()) == 1
        assert H_marginal(table, (0,)) == sym_log(Fraction(n))
        assert H_marginal(table, (1,)) == sym_log(Fraction(n))
        assert H_marginal(table, (0, 1)) == sym_log(Fraction(2 * n))
        # eq:2 H(cd)=H(abc)=H(abd)=2n sum [[p_i]]
        h_eq2 = add_logs(*[(Fraction(2 * n), sym_ent(pi)) for pi in p_list])
        assert H_marginal(table, (2, 3)) == h_eq2
        assert H_marginal(table, (0, 1, 2)) == h_eq2
        assert H_marginal(table, (0, 1, 3)) == h_eq2

        # Compute Ingleton score both directly and via eq:6
        i_ab = I_pair(table, (0,), (1,))
        ing_table = add_logs(
            (-1, i_ab),
            (1, I_cond(table, (0,), (1,), (2,))),
            (1, I_cond(table, (0,), (1,), (3,))),
            (1, I_pair(table, (2,), (3,))),
        )
        xs = [Fraction(2 * n) * pi for pi in p_list] + [Fraction(0)]
        ing_eq6 = add_logs(
            *[(-3, sym_ent(xs[i])) for i in range(k)],
            *[(2, sym_ent(xs[i] + xs[i + 1])) for i in range(k)],
            (1, sym_ent(2 * xs[0])),
            (-1, sym_ent(Fraction(2))),
        )
        assert ing_table == ing_eq6
        if idx == 0:
            # Must simplify identically to log(4/5) = 2*log(2) - log(5)
            assert ing_eq6 == sym_log(Fraction(4, 5))
            # Check stationarity eq:8 at x0=4/5, x1=1/5
            x0, x1 = xs[0], xs[1]
            eq8_0 = ((x0 + x0) ** 2 * (x0 + x1) ** 2) / (x0**3)
            eq8_1 = ((x0 + x1) ** 2 * (x1 + Fraction(0)) ** 2) / (x1**3)
            assert eq8_0 == eq8_1 == Fraction(5)
            n4_score = {str(p): str(v) for p, v in ing_eq6.items()}

    return {"n4_optimal_score_prime_logs": n4_score, "necklaces_tested": len(configs)}


def verify_erasure_channels() -> dict[str, object]:
    """Verify symmetric binary erasure regimes: p<=1/4, 1/4<=p<=1/2, and p=1/2 (conj:half)."""
    # 1. p <= 1/4: 6-atom construction has z(0,0) = 0
    for p in (Fraction(1, 8), Fraction(1, 6), Fraction(1, 5), Fraction(1, 4)):
        t1 = {
            (1, 0, 0, 0): p,
            (0, 1, 1, 1): p,
            (1, 1, 0, 0): Fraction(1, 4) - p,
            (1, 1, 1, 1): Fraction(1, 4) - p,
            (1, 1, 0, 1): Fraction(1, 4),
            (1, 1, 1, 0): Fraction(1, 4),
        }
        assert sum(t1.values()) == 1
        assert I_cond(t1, (0,), (1,), (2,)) == {}
        assert I_cond(t1, (0,), (1,), (3,)) == {}
        assert I_pair(t1, (2,), (3,)) == {}

    # 2. 1/4 <= p <= 1/2: z_p(0,0) = log(2) - h(2p)
    p_mid_vals = []
    for p in (Fraction(1, 3), Fraction(3, 8), Fraction(2, 5)):
        t2 = {
            (1, 0, 0, 0): p,
            (0, 1, 1, 1): p,
            (1, 1, 0, 1): Fraction(1, 2) - p,
            (1, 1, 1, 0): Fraction(1, 2) - p,
        }
        assert sum(t2.values()) == 1
        assert I_cond(t2, (0,), (1,), (2,)) == {}
        assert I_cond(t2, (0,), (1,), (3,)) == {}
        r_formula = add_logs((2, bin_h(p)), (-1, bin_h(2 * p)), (-2 * p, sym_log(Fraction(2))))
        assert I_pair(t2, (0,), (1,)) == r_formula
        z_formula = add_logs((1, sym_log(Fraction(2))), (-1, bin_h(2 * p)))
        assert I_pair(t2, (2,), (3,)) == z_formula
        p_mid_vals.append(str(p))

    # 3. p = 1/2 (conj:half) 4-atom curve: alpha * beta = 1/2 gives I(c,d) = 0
    for alpha, beta in ((Fraction(3, 4), Fraction(2, 3)), (Fraction(4, 5), Fraction(5, 8)), (Fraction(1, 2), Fraction(1))):
        t3 = {
            (0, 1, 0, 0): Fraction(3, 2) - alpha - beta,
            (0, 1, 0, 1): alpha - Fraction(1, 2),
            (0, 1, 1, 0): beta - Fraction(1, 2),
            (1, 0, 1, 1): Fraction(1, 2),
        }
        assert sum(t3.values()) == 1 and all(v >= 0 for v in t3.values())
        assert I_pair(t3, (2,), (3,)) == {}
        x_val = add_logs((1, sym_ent(beta - Fraction(1, 2))), (1, sym_ent(Fraction(1, 2))), (-1, sym_ent(beta)))
        y_val = add_logs((1, sym_ent(alpha - Fraction(1, 2))), (1, sym_ent(Fraction(1, 2))), (-1, sym_ent(alpha)))
        assert I_cond(t3, (0,), (1,), (2,)) == x_val
        assert I_cond(t3, (0,), (1,), (3,)) == y_val

    return {"smallp_verified": 4, "midp_verified": p_mid_vals, "half_curve_pts": 3}


def main() -> int:
    bells = verify_ringing_bells()
    neck = verify_necklace_family_and_n4_optimum()
    eras = verify_erasure_channels()

    payload = {
        "arxiv_id": "2612.04559",
        "title": "On the Structure and Geometry of the Ingleton Region for Pairs of Random Variables",
        "ringing_bells": bells,
        "necklace_family": neck,
        "erasure_channels": eras,
        "overall": "ALL PASS",
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha = hashlib.sha256(raw).hexdigest()
    payload["cert_sha256"] = cert_sha
    cert_path = HERE / "cert_ingleton_region.json"
    cert_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"OVERALL: ALL PASS\nCERT_SHA256: {cert_sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
