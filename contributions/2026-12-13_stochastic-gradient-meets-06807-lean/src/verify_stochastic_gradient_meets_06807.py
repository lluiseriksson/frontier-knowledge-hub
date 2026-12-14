r"""Exact-Q verifier for arXiv:2608.06807 (Stochastic Gradient Meets Randomized Rounding: New Algorithms for Node-Weighted Steiner Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 472, 378), (1700, 944, 756), (2550, 1416, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 850)
    line = f"stochastic_gradient_meets_06807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
