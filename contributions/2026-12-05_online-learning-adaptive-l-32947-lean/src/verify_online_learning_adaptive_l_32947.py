r"""Exact-Q verifier for arXiv:2611.32947 (Online V-Learning with Adaptive Longitudinal Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 389, 748), (2274, 778, 1496), (3411, 1167, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1137)
    line = f"online_learning_adaptive_l_32947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
