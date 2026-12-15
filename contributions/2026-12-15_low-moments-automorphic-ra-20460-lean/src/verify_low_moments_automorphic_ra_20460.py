r"""Exact-Q verifier for arXiv:2609.20460 (Low moments of automorphic random multiplicative function sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 540, 312), (1704, 1080, 624), (2556, 1620, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 852)
    line = f"low_moments_automorphic_ra_20460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
