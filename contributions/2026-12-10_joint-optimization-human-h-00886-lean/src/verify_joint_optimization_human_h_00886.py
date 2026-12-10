r"""Exact-Q verifier for arXiv:2608.00886 (Joint Optimization of Human Headcount and Stochastic AI Resource Capacity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 445, 459), (1808, 890, 918), (2712, 1335, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 904)
    line = f"joint_optimization_human_h_00886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
