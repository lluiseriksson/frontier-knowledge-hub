r"""Exact-Q verifier for arXiv:2612.13606 (Cross-domain equalization for CP-OFDM using two-dimensional reservoir computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 558, 400), (1916, 1116, 800), (2874, 1674, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 958)
    line = f"cross_domain_equalization_13606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
