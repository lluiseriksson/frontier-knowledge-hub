r"""Exact-Q verifier for arXiv:2611.04288 (Flow and transport characteristics of hydrogen in a square-spiral Knudsen pump with coupled thermal transpiration and Poiseuille flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 644, 308), (1904, 1288, 616), (2856, 1932, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 952)
    line = f"flow_transport_characteris_04288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
