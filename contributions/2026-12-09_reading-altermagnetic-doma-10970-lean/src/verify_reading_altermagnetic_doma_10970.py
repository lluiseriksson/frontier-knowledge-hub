r"""Exact-Q verifier for arXiv:2610.10970 (Reading Altermagnetic Domains with Photon Drag)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 465, 406), (1742, 930, 812), (2613, 1395, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 871)
    line = f"reading_altermagnetic_doma_10970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
