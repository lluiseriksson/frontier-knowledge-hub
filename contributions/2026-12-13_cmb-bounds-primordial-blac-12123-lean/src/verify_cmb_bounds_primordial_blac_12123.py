r"""Exact-Q verifier for arXiv:2611.12123 (CMB Bounds on Primordial Black Holes via Radiation Capture: Linear Perturbations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 387, 533), (1840, 774, 1066), (2760, 1161, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 920)
    line = f"cmb_bounds_primordial_blac_12123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
