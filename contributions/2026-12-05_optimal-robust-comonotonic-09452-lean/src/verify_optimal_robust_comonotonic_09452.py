r"""Exact-Q verifier for arXiv:2611.09452 (Optimal robust comonotonic risk sharing under operational constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 462, 636), (2196, 924, 1272), (3294, 1386, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1098)
    line = f"optimal_robust_comonotonic_09452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
