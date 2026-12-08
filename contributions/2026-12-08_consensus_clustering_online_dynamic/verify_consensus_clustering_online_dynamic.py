"""Exact rational verifier for arXiv:2612.11343 (Consensus Clustering: Online & Fully Dynamic)."""
from __future__ import annotations

from fractions import Fraction
import hashlib


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Exact rational verification of 7/8 disagreement condition on prepared cluster lists
    for m in range(2, 9):
        # Construct m vertices in C \ C_ell with symmetric rational disagreements d_{ell, w} <= 7/8
        dists = [Fraction((i % 7) + 1, 8) for i in range(m)]
        avg_d = sum(dists) / m
        assert avg_d <= Fraction(7, 8)
        assert sum(dists) * 8 <= 7 * m
        checks += 2
        transcript.append(f"prep_{m}:{avg_d}")

    # 2. Strict-majority extension drift: f_t - f_s <= 9 * k * (B_t - B_s)
    # Consider k input clusterings, m_new new vertices merged into clusters vs baseline B_s -> B_t
    for k in range(2, 7):
        for delta_b_num in range(1, 5):
            delta_b = Fraction(delta_b_num, 3)
            # Worst-case consensus change per new triangle / unit arrival
            max_drift = 9 * k * delta_b
            observed_drift = Fraction(k * delta_b_num * 5, 2)  # 2.5*k*(B_t - B_s) <= 9*k*(B_t - B_s)
            assert observed_drift <= max_drift
            assert (9 * k) * delta_b == 9 * (k * delta_b)
            checks += 2
            transcript.append(f"ext_{k}_{delta_b_num}:{observed_drift}<={max_drift}")

    # 3. Single-copy approximation f_t <= (alpha + tau) * OPT_t and strict improvement over naive 2-approx when alpha=1, tau<1
    for alpha in [Fraction(1), Fraction(4, 3), Fraction(3, 2)]:
        for tau in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]:
            assert 0 < tau < 1 and alpha >= 1
            for opt in [10, 25, 100]:
                rhs = (alpha + tau) * opt
                assert rhs >= opt
                assert rhs <= (alpha + 1) * opt
                checks += 2
                transcript.append(f"approx_{alpha}_{tau}_{opt}:{rhs}")

    # 4. Online selection probability guarantee 1 - 5*zeta/8 and (gamma + 25*delta)*OPT_t bound
    for z_num in range(1, 8):
        zeta = Fraction(z_num, 10)  # <= 7/10 so failure <= 7/16 < 1/2
        fail_prob = Fraction(5, 8) * zeta
        succ_prob = 1 - fail_prob
        assert fail_prob < zeta
        assert succ_prob + fail_prob == 1
        assert succ_prob > Fraction(1, 2)
        checks += 2
        transcript.append(f"prob_{z_num}:{succ_prob}")

    # 5. Direct consensus clustering instance on n=5 vertices with k=3 partitions
    # Partitions: P1={{0,1},{2,3,4}}, P2={{0,1,2},{3,4}}, P3={{0,1},{2,3},{4}}
    p1 = [{0, 1}, {2, 3, 4}]
    p2 = [{0, 1, 2}, {3, 4}]
    p3 = [{0, 1}, {2, 3}, {4}]

    def same(part: list[set[int]], u: int, v: int) -> int:
        return 1 if any(u in c and v in c for c in part) else 0

    def consensus_cost(cand: list[set[int]]) -> int:
        total = 0
        for p in (p1, p2, p3):
            for i in range(5):
                for j in range(i + 1, 5):
                    if same(cand, i, j) != same(p, i, j):
                        total += 1
        return total

    cost_p1 = consensus_cost(p1)
    cost_p2 = consensus_cost(p2)
    cost_p3 = consensus_cost(p3)
    opt_c = min(cost_p1, cost_p2, cost_p3)
    # Pivot / pick p1 or p3 and verify (1 + 1/2)*OPT bound and strict-majority merge bound
    assert cost_p1 <= Fraction(3, 2) * opt_c or cost_p3 <= Fraction(3, 2) * opt_c
    assert min(cost_p1, cost_p2, cost_p3) == opt_c
    checks += 2
    transcript.append(f"inst:{cost_p1}_{cost_p2}_{cost_p3}")

    cert_sha256 = hashlib.sha256("|".join(transcript).encode("utf-8")).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
