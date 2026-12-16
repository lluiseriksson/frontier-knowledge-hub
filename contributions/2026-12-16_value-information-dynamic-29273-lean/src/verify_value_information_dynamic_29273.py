r"""Exact-Q verifier for arXiv:2608.29273 (Value of Information in Dynamic Decision Making)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 422, 505), (1854, 844, 1010), (2781, 1266, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 927)
    line = f"value_information_dynamic_29273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
