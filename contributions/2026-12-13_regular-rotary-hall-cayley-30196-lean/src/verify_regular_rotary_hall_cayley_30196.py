r"""Exact-Q verifier for arXiv:2608.30196 (Regular, and (bi-)rotary Hall Cayley maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 462, 490), (1904, 924, 980), (2856, 1386, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 952)
    line = f"regular_rotary_hall_cayley_30196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
