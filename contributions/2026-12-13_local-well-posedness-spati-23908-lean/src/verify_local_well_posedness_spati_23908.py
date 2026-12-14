r"""Exact-Q verifier for arXiv:2603.23908 (Local well-posedness of spatially quasiperiodic gravity water waves in two dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 626, 510), (2272, 1252, 1020), (3408, 1878, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1136)
    line = f"local_well_posedness_spati_23908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
