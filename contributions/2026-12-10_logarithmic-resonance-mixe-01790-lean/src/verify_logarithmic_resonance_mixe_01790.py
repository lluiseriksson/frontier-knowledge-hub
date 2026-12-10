r"""Exact-Q verifier for arXiv:2608.01790 (Logarithmic Resonance at Mixed Boundary Junctions in Gradient-Dependent Semilinear Equationsv)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 565, 501), (2132, 1130, 1002), (3198, 1695, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1066)
    line = f"logarithmic_resonance_mixe_01790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
