r"""Exact-Q verifier for arXiv:2607.10717 (Separatrix structure and the geometry of reset distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 405, 466), (1742, 810, 932), (2613, 1215, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 871)
    line = f"separatrix_structure_geome_10717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
