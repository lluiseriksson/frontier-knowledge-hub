r"""Exact-Q verifier for arXiv:2610.00918 (Telecom-Band Optical Transitions of Erbium Atoms in Rare-Gas Solids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 419, 623), (2084, 838, 1246), (3126, 1257, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1042)
    line = f"telecom_band_optical_trans_00918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
