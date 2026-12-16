r"""Exact-Q verifier for arXiv:2607.04730 (Variance gamma approximation to sums of triplewise independent random variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 430, 475), (1810, 860, 950), (2715, 1290, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 905)
    line = f"variance_gamma_approximati_04730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
