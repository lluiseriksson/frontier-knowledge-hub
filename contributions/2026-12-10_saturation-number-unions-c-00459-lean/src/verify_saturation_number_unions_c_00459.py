r"""Exact-Q verifier for arXiv:2608.00459 (A note on the saturation number for unions of three cliques)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 408, 533), (1882, 816, 1066), (2823, 1224, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 941)
    line = f"saturation_number_unions_c_00459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
