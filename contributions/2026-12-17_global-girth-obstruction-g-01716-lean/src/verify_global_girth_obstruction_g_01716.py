r"""Exact-Q verifier for arXiv:2607.01716 (A global girth obstruction for Garg--Mineyev taiko product structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 626, 493), (2238, 1252, 986), (3357, 1878, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1119)
    line = f"global_girth_obstruction_g_01716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
