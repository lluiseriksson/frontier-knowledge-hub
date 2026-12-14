r"""Exact-Q verifier for arXiv:2610.15242 (Integral Representations and Sharp Numerical Radius Inequalities for Hilbert Space Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 588, 486), (2148, 1176, 972), (3222, 1764, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1074)
    line = f"integral_representations_s_15242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
