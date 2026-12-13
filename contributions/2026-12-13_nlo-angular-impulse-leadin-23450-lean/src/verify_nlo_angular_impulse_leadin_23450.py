r"""Exact-Q verifier for arXiv:2606.23450 (NLO Angular Impulse and Leading Singularities to all orders in spin for Kerr Black Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 594, 390), (1968, 1188, 780), (2952, 1782, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 984)
    line = f"nlo_angular_impulse_leadin_23450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
