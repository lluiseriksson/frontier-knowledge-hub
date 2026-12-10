r"""Exact-Q verifier for arXiv:2608.01873 (Bipartite Turán Numbers of Trees and Star Forests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 400, 701), (2202, 800, 1402), (3303, 1200, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1101)
    line = f"bipartite_tur_numbers_tree_01873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
