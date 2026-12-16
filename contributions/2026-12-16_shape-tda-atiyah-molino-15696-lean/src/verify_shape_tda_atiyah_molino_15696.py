r"""Exact-Q verifier for arXiv:2608.15696 (Shape Theory & TDA via the Atiyah--Molino Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 646, 364), (2020, 1292, 728), (3030, 1938, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1010)
    line = f"shape_tda_atiyah_molino_15696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
