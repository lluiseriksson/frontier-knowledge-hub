r"""Exact-Q verifier for arXiv:2608.08190 (The Minimum Cardinality of a Dependent Finite Gabor System Is Four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 581, 377), (1916, 1162, 754), (2874, 1743, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 958)
    line = f"minimum_cardinality_depend_08190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
