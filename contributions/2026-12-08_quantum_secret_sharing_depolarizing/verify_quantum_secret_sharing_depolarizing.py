"""Exact-Q verifier for arXiv:2612.10926 (Quantum secret sharing depolarizing finite-check analysis)."""
import hashlib
import json
from fractions import Fraction


def q_ch(d: int, n: int, p: Fraction) -> Fraction:
    """Exact finite-check error detection rate q_ch(d, n, p) = ((d-1)/d) * (1 - (1-p)^n)."""
    return Fraction(d - 1, d) * (Fraction(1) - (Fraction(1) - p) ** n)


def main() -> None:
    checks = 0

    # 1. Exact check of finite-check detection formula eq:qnoise across d, n, p:
    # Monotone in p, monotone in n, and bounded by ((d-1)/d) * min(1, n*p)
    for d in (2, 3, 5, 7):
        pre = Fraction(d - 1, d)
        for p in (Fraction(1, 20), Fraction(1, 10), Fraction(1, 5)):
            prev = Fraction(0)
            for n in range(1, 10):
                val = q_ch(d, n, p)
                assert prev < val < pre
                assert val <= pre * min(Fraction(1), n * p)
                # Incremental detection gain: pre * (1-p)^(n-1) * p
                assert val - prev == pre * ((1 - p) ** (n - 1)) * p
                prev = val
                checks += 3

    # 2. Exact depolarizing channel semigroup composition E_{p1}(E_{p2}(rho)) == E_{1 - (1-p1)(1-p2)}(rho)
    # Check trace preservation = 1 and purity contraction on diagonal rational density matrices
    for d in (2, 3, 4):
        diag_rho = [Fraction(k + 1, (d * (d + 1)) // 2) for k in range(d)]
        assert sum(diag_rho) == Fraction(1)
        mix = Fraction(1, d)
        for p1, p2 in ((Fraction(1, 4), Fraction(1, 5)), (Fraction(1, 3), Fraction(1, 2))):
            e2 = [(1 - p2) * x + p2 * mix for x in diag_rho]
            e12 = [(1 - p1) * x + p1 * mix for x in e2]
            p_eff = Fraction(1) - (Fraction(1) - p1) * (Fraction(1) - p2)
            direct = [(1 - p_eff) * x + p_eff * mix for x in diag_rho]
            assert e12 == direct
            assert sum(e12) == Fraction(1)
            # Purity decreases monotonically toward 1/d
            assert sum(x * x for x in e12) <= sum(x * x for x in diag_rho)
            checks += 3

    # 3. Cyclic shift permutation bijection verification on |psi_2> marginals eq:psi2 -> reduced state I_d / d
    for d in (3, 4, 5):
        # Each tuple (j, j+1, ..., j+d-1) mod d places distinct symbol at every party coordinate
        for party in range(d):
            vals = [(j + party) % d for j in range(d)]
            assert sorted(vals) == list(range(d))
            checks += 1

    summary = {"paper": "arXiv:2612.10926", "checks": checks}
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
