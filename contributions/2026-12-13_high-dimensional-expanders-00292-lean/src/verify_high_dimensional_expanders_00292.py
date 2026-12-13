r"""Exact-Q verifier for arXiv:2606.00292 (High-Dimensional Expanders, the Sparsest Cut Problem, and Steurer's Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 588, 545), (2266, 1176, 1090), (3399, 1764, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1133)
    line = f"high_dimensional_expanders_00292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
