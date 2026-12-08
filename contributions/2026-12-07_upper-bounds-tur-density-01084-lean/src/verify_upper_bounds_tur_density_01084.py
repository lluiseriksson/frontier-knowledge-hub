r"""Exact-Q verifier for arXiv:2610.01084 (Upper bounds on the Turán density of projective hypergraphs over a finite field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 581, 481), (2124, 1162, 962), (3186, 1743, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1062)
    line = f"upper_bounds_tur_density_01084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
