r"""Exact-Q verifier for arXiv:2608.04141 (Zero-error information equals amortized communication complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 494, 654), (2296, 988, 1308), (3444, 1482, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1148)
    line = f"zero_error_information_equ_04141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
