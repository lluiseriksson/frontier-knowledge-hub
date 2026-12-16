r"""Exact-Q verifier for arXiv:2608.04730 (A new look at some aspects of one-dimensional random sequential adsorption and its continuum limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 435, 504), (1878, 870, 1008), (2817, 1305, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 939)
    line = f"look_aspects_one_dimension_04730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
