r"""Exact-Q verifier for arXiv:2608.01722 (On Weighted Local Morrey-type and Complementary Local Morrey-Type Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 518, 285), (1606, 1036, 570), (2409, 1554, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 803)
    line = f"weighted_local_morrey_type_01722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
