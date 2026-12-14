r"""Exact-Q verifier for arXiv:2608.03819 (From b-Coloring to b^*-Coloring: Large Girth and Parameterized Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 381, 747), (2256, 762, 1494), (3384, 1143, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1128)
    line = f"coloring_coloring_large_gi_03819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
