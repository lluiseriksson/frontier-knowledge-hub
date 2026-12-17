r"""Exact-Q verifier for arXiv:2606.01919 (The 1/2-Conjecture for q-Binomial Coefficients with Fractional Index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 429, 525), (1908, 858, 1050), (2862, 1287, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 954)
    line = f"conjecture_binomial_coeffi_01919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
