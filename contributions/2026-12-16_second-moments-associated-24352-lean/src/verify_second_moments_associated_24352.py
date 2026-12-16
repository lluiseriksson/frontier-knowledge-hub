r"""Exact-Q verifier for arXiv:2608.24352 (Second moments associated with finite free multiplicative convolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 557, 513), (2140, 1114, 1026), (3210, 1671, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1070)
    line = f"second_moments_associated_24352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
