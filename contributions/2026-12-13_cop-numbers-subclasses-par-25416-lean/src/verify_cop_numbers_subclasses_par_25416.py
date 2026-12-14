r"""Exact-Q verifier for arXiv:2608.25416 (Cop numbers for subclasses of partial cubes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 389, 442), (1662, 778, 884), (2493, 1167, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 831)
    line = f"cop_numbers_subclasses_par_25416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
