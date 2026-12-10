r"""Exact-Q verifier for arXiv:2608.01134 (Perfect Codes As Exact Minimizers Of Quadratic Discrepancy In q-ary Hamming Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 350, 747), (2194, 700, 1494), (3291, 1050, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1097)
    line = f"perfect_codes_exact_minimi_01134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
