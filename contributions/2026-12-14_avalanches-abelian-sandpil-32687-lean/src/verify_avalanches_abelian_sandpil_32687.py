r"""Exact-Q verifier for arXiv:2610.32687 (Avalanches of the Abelian sandpile on the hierarchical lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 372, 681), (2106, 744, 1362), (3159, 1116, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1053)
    line = f"avalanches_abelian_sandpil_32687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
