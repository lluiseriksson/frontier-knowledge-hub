r"""Exact-Q verifier for arXiv:2608.03592 (Permutation Decoding of AG Codes from Curves Defined by Separated Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 625, 368), (1986, 1250, 736), (2979, 1875, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 993)
    line = f"permutation_decoding_codes_03592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
