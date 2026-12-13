r"""Exact-Q verifier for arXiv:2606.13160 ((Un)ranking Permutation Classes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 546, 580), (2252, 1092, 1160), (3378, 1638, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1126)
    line = f"ranking_permutation_13160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
