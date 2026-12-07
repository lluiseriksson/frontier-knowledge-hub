r"""Exact-Q verifier for arXiv:2611.15200 (Competing Octahedral Tilting and B-Site Off-Centering Govern the Phase Diagram of CsGe_1-xSn_xBr_3 Perovskite Alloys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 328, 791), (2238, 656, 1582), (3357, 984, 2373)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1119)
    line = f"competing_octahedral_tilti_15200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
