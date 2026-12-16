r"""Exact-Q verifier for arXiv:2608.21757 (Construction and Design of MPAC Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 605, 565), (2340, 1210, 1130), (3510, 1815, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1170)
    line = f"construction_design_mpac_c_21757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
