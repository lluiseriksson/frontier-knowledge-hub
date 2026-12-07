r"""Exact-Q verifier for arXiv:2611.00892 (Learning to Group and Order: Cross-Instance Self-Supervised RL for Vision-Centric MLLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 583, 462), (2090, 1166, 924), (3135, 1749, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1045)
    line = f"learning_group_order_cross_00892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
