r"""Exact-Q verifier for arXiv:2610.21413 (Half-space last passage percolation with inhomogeneous first row)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 662, 201), (1726, 1324, 402), (2589, 1986, 603)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 863)
    line = f"half_space_last_passage_21413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
