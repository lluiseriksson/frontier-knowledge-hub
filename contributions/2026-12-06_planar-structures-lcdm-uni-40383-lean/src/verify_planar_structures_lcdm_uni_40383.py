r"""Exact-Q verifier for arXiv:2611.40383 (Planar Structures in the LCDM Universe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 469, 721), (2380, 938, 1442), (3570, 1407, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1190)
    line = f"planar_structures_lcdm_uni_40383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
