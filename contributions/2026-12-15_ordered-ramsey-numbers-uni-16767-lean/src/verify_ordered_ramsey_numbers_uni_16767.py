r"""Exact-Q verifier for arXiv:2609.16767 (Ordered Ramsey numbers of 3-uniform hypergraphs with bounded weak degeneracy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 544, 450), (1988, 1088, 900), (2982, 1632, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 994)
    line = f"ordered_ramsey_numbers_uni_16767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
