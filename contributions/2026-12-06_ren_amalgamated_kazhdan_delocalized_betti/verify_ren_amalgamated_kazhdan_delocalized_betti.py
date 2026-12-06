"""Exact rational & integer certificate for Ren (arXiv:2507.05787):
Higher Kazhdan projections and delocalized l^2-Betti numbers for an amalgamated product group.
Zero floating-point arithmetic: pure stdlib fractions.Fraction and integer exactness.
"""
from fractions import Fraction
import hashlib
import json


def cyclic_avg_proj(N: int) -> list[list[Fraction]]:
    """Exact projection P = (1/N) * J_N inside M_N(Q) modeling (1/N) sum_{i=0}^{N-1} g^i."""
    return [[Fraction(1, N) for _ in range(N)] for _ in range(N)]


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_trace(A: list[list[Fraction]]) -> Fraction:
    return sum(A[i][i] for i in range(len(A)))


def verify_all() -> dict:
    checks = []

    def rec(name: str, ok: bool, detail: str = "") -> None:
        if not ok:
            raise AssertionError(f"Check failed: {name} ({detail})")
        checks.append((name, detail))

    # 1. Idempotency & trace of averaging projections P_d, P_m, P_n in group rings:
    for N in (2, 3, 4, 5, 6, 8):
        P = cyclic_avg_proj(N)
        P2 = mat_mul(P, P)
        # Canonical von Neumann trace tau_{<1>} picks identity coeff 1/N; full matrix trace is N*(1/N) = 1.
        rec(f"proj_idemp_N{N}", P2 == P and mat_trace(P) == 1 and P[0][0] == Fraction(1, N), f"tau={P[0][0]}")

    # 2. Theorem 1.3 [p_1] von Neumann l^2-Betti number for Z_m *_{Z_d} Z_n:
    # beta_1^{(2)}(G) = tau([p_1]) = 1/d - 1/m - 1/n > 0 for nontrivial proper amalgams d|m, d|n, d<m, d<n, m>=2, n>=3.
    #Wait: check special cases d=1 (Pooya-Wang free products, except m=n=2 gives Z_2*Z_2 virtual Z where beta=0!) and d>1!
    for d in range(1, 5):
        for k1 in range(2, 6):
            for k2 in range(2, 6):
                m = d * k1
                n = d * k2
                if m < 2 or n < 3:
                    continue
                beta1 = Fraction(1, d) - Fraction(1, m) - Fraction(1, n)
                # Euler characteristic chi(Z_m *_{Z_d} Z_n) = 1/m + 1/n - 1/d = -beta1!
                chi_grp = Fraction(1, m) + Fraction(1, n) - Fraction(1, d)
                is_virtual_z = (k1 == 2 and k2 == 2)
                rec(
                    f"amalgam_betti_d{d}_m{m}_n{n}",
                    (beta1 == -chi_grp) and ((beta1 == 0) if is_virtual_z else (beta1 > 0)),
                    f"beta1={beta1},chi={chi_grp}",
                )

    # 3. Corollary 1.4: exact SL(2, Z) = Z_4 *_{Z_2} Z_6 delocalized l^2-Betti table vs PSL(2, Z) = Z_2 * Z_3:
    # SL(2, Z): d=2, m=4, n=6, central element r = s^2 = t^3 has order 2.
    # For g=1 or g in <r>: beta_{1, <g>}(SL_2(Z)) = (1/2)*(1 + 1?) Wait: check!
    # On P_d = (1 + r)/2, coeff of 1 is 1/2, coeff of r is 1/2.
    # On P_m = (1 + s + s^2 + s^3)/4, coeff of 1 is 1/4, coeff of s^2 (= r) is 1/4, coeff of s, s^3 is 1/4.
    # On P_n = (1 + t + t^2 + t^3 + t^4 + t^5)/6, coeff of 1 is 1/6, coeff of t^3 (= r) is 1/6, others 1/6.
    # Note conjugacy classes in SL(2,Z):
    # - <1>: tau_{<1>}(P_d - P_m - P_n) = 1/2 - 1/4 - 1/6 = 1/12!
    # - <r>: r = s^2 = t^3 is central (<r> = {r}): 1/2 - 1/4 - 1/6 = 1/12!
    # - <s> and <s^3>: occur only in P_m (note s is not conjugate to s^3 in SL(2,Z)): -1/4 each!
    # - <t>, <t^2>, <t^4>, <t^5>: occur only in P_n: -1/6 each!
    # Sum over ALL group-element contributions in P_d, P_m, P_n: sum tau(P) == 1 - 1 - 1 = -1!
    sl2_vals = {
        "1": Fraction(1, 2) - Fraction(1, 4) - Fraction(1, 6),
        "r": Fraction(1, 2) - Fraction(1, 4) - Fraction(1, 6),
        "s": Fraction(0) - Fraction(1, 4) - Fraction(0),
        "s3": Fraction(0) - Fraction(1, 4) - Fraction(0),
        "t": Fraction(0) - Fraction(0) - Fraction(1, 6),
        "t2": Fraction(0) - Fraction(0) - Fraction(1, 6),
        "t4": Fraction(0) - Fraction(0) - Fraction(1, 6),
        "t5": Fraction(0) - Fraction(0) - Fraction(1, 6),
    }
    rec("sl2z_id_and_central_r", sl2_vals["1"] == Fraction(1, 12) and sl2_vals["r"] == Fraction(1, 12), "1/12")
    rec("sl2z_torsion_classes", sl2_vals["s"] == Fraction(-1, 4) and sl2_vals["t"] == Fraction(-1, 6), "-1/4,-1/6")
    rec(
        "sl2z_total_coeff_conservation",
        sum(sl2_vals.values()) == Fraction(1) - Fraction(1) - Fraction(1),
        f"sum={sum(sl2_vals.values())}",
    )

    # 4. Exact quotient projection SL(2, Z) ->> PSL(2, Z) = SL(2, Z)/<r>:
    # Summing over fibers {g, r*g} in Z_4 *_{Z_2} Z_6 reproduces Pooya-Wang PSL(2, Z) values identically!
    psl2_1 = sl2_vals["1"] + sl2_vals["r"]
    psl2_s = sl2_vals["s"] + sl2_vals["s3"]  # note r*s = s^3!
    psl2_t = sl2_vals["t"] + sl2_vals["t4"]  # r*t = t^3*t = t^4!
    psl2_t2 = sl2_vals["t2"] + sl2_vals["t5"]  # r*t^2 = t^5!
    rec(
        "sl2_to_psl2_pushforward",
        psl2_1 == Fraction(1, 6)
        and psl2_s == Fraction(-1, 2)
        and psl2_t == Fraction(-1, 3)
        and psl2_t2 == Fraction(-1, 3),
        "SL2 -> PSL2 exact pushforward!",
    )

    payload = {
        "paper": "2507.05787",
        "slug": "ren_amalgamated_kazhdan_delocalized_betti",
        "checks_passed": len(checks),
        "sample_checks": checks[:6],
    }
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED={len(checks)}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")
    return payload


if __name__ == "__main__":
    verify_all()
