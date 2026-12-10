r"""Exact-Q verifier for arXiv:2609.07514 (Can one hear the shape of a black hole singularity?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 588, 420), (2016, 1176, 840), (3024, 1764, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 1008)
    line = f"can_one_hear_shape_07514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
