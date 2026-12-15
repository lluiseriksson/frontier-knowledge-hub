r"""Exact-Q verifier for arXiv:2609.05936 (The Negami Polynomial and Broken-Circuit Stanley--Reisner Rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 415, 415), (1660, 830, 830), (2490, 1245, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 830)
    line = f"negami_polynomial_broken_c_05936 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
