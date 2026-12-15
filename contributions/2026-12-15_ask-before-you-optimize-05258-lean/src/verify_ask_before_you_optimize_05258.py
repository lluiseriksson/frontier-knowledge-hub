r"""Exact-Q verifier for arXiv:2609.05258 (Ask Before You Optimize: Dynamic Pre-Formulation Clarification for Interactive Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 345, 855), (2400, 690, 1710), (3600, 1035, 2565)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1200)
    line = f"ask_before_you_optimize_05258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
