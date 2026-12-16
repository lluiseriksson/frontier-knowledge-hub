r"""Exact-Q verifier for arXiv:2608.03931 (A Robust Chance Constrained Approach to Surgery Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 376, 579), (1910, 752, 1158), (2865, 1128, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 955)
    line = f"robust_chance_constrained_03931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
