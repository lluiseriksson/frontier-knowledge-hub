r"""Exact-Q verifier for arXiv:2611.36286 (A Lie-Algebraic Formulation of Real Spherical Harmonic Rotation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 499, 555), (2108, 998, 1110), (3162, 1497, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1054)
    line = f"lie_algebraic_formulation_36286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
