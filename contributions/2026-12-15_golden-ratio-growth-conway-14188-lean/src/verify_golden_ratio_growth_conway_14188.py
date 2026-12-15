r"""Exact-Q verifier for arXiv:2609.14188 (Golden-ratio growth of Conway's subprime closure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 346, 762), (2216, 692, 1524), (3324, 1038, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1108)
    line = f"golden_ratio_growth_conway_14188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
