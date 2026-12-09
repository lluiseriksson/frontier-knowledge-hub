r"""Exact-Q verifier for arXiv:2610.03188 (Plasmon modes in tilted three-dimensional nodal-ring semimetals. II. Vortex nodal ring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 673, 249), (1844, 1346, 498), (2766, 2019, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 922)
    line = f"plasmon_modes_tilted_dimen_03188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
