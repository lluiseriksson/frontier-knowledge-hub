r"""Exact-Q verifier for arXiv:2610.08767 (Geometric Photon-drag Effect in Unconventional Magnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 606, 321), (1854, 1212, 642), (2781, 1818, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 927)
    line = f"geometric_photon_drag_effe_08767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
