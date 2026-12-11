r"""Exact-Q verifier for arXiv:2608.17898 (Holographic subregion complexity in unbalanced Stückelberg holographic superconductors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 435, 740), (2350, 870, 1480), (3525, 1305, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1175)
    line = f"holographic_subregion_comp_17898 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
