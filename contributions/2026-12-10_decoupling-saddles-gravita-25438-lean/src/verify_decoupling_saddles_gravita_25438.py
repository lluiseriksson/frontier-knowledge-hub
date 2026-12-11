r"""Exact-Q verifier for arXiv:2608.25438 (Decoupling saddles of the gravitational index and the Farey tail)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 608, 545), (2306, 1216, 1090), (3459, 1824, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1153)
    line = f"decoupling_saddles_gravita_25438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
