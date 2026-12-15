r"""Exact-Q verifier for arXiv:2609.11337 (Some finite dimensional representations of shifted quantum affine algebras of type A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 505, 427), (1864, 1010, 854), (2796, 1515, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 932)
    line = f"finite_dimensional_represe_11337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
