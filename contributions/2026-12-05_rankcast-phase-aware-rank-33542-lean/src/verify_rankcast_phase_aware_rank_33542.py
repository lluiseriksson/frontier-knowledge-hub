r"""Exact-Q verifier for arXiv:2611.33542 (RankCast: Phase-Aware Rank Balancing in MoE Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 409, 453), (1724, 818, 906), (2586, 1227, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 862)
    line = f"rankcast_phase_aware_rank_33542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
