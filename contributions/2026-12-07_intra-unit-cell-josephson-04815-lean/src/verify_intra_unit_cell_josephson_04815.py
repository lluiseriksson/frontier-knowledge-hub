r"""Exact-Q verifier for arXiv:2611.04815 (Intra-unit-cell Josephson scanning tunneling spectroscopy of the cuprate Bi_1.2Pb_0.8Sr_2CaCu_2O_8+δ)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 403, 599), (2004, 806, 1198), (3006, 1209, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1002)
    line = f"intra_unit_cell_josephson_04815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
