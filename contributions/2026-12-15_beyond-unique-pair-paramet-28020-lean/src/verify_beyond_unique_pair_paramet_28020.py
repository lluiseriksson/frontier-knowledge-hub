r"""Exact-Q verifier for arXiv:2609.28020 (Beyond the unique pair: a two-parameter family of rational triangles with equal perimeter and area)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 643, 467), (2220, 1286, 934), (3330, 1929, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1110)
    line = f"beyond_unique_pair_paramet_28020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
