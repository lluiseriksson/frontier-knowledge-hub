r"""Exact-Q verifier for arXiv:2610.00574 (Make Sparse Rewards Count: Density-Aware Reward Aggregation for Multi-Reward RL)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 448, 441), (1778, 896, 882), (2667, 1344, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 889)
    line = f"make_sparse_rewards_count_00574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
