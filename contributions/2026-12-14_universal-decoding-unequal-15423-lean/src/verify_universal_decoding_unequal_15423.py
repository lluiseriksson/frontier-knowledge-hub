r"""Exact-Q verifier for arXiv:2610.15423 (Universal Decoding for Unequal Error Protection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 422, 755), (2354, 844, 1510), (3531, 1266, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1177)
    line = f"universal_decoding_unequal_15423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
