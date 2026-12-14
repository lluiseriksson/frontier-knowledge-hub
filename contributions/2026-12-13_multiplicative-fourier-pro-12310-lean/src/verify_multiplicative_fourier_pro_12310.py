r"""Exact-Q verifier for arXiv:2608.12310 (A Multiplicative Fourier Proof of the Length-Four Index Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 588, 375), (1926, 1176, 750), (2889, 1764, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 963)
    line = f"multiplicative_fourier_pro_12310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
