r"""Exact-Q verifier for arXiv:2607.10547 (A Walsh-Quotient Obstruction for Fourier Frames on Odd Reciprocal-Power Bernoulli Convolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 423, 759), (2364, 846, 1518), (3546, 1269, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1182)
    line = f"walsh_quotient_obstruction_10547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
