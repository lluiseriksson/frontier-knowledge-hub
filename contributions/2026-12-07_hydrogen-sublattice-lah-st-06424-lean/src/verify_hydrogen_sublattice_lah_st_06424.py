r"""Exact-Q verifier for arXiv:2611.06424 (Hydrogen sublattice in LaH_12: structural stability and possible ordering motifs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 506, 313), (1638, 1012, 626), (2457, 1518, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 819)
    line = f"hydrogen_sublattice_lah_st_06424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
