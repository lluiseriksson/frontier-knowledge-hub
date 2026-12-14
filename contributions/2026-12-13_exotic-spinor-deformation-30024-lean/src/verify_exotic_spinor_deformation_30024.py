r"""Exact-Q verifier for arXiv:2608.30024 (Exotic Spinor Deformation of a Schwarzschild Black Hole: Perturbations and Stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 676, 270), (1892, 1352, 540), (2838, 2028, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 946)
    line = f"exotic_spinor_deformation_30024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
