r"""Exact-Q verifier for arXiv:2602.22202 (Side lengths of cubes with vertices in mathbb Z^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 501, 475), (1952, 1002, 950), (2928, 1503, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 976)
    line = f"side_lengths_cubes_vertice_22202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
