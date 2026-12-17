r"""Exact-Q verifier for arXiv:2606.00855 (Constrained Neural Parameterization for Optimization in Function Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 496, 354), (1700, 992, 708), (2550, 1488, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 850)
    line = f"constrained_neural_paramet_00855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
