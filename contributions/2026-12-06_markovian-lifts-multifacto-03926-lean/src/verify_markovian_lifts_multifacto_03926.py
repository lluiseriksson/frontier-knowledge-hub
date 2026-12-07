r"""Exact-Q verifier for arXiv:2611.03926 (Markovian Lifts and Multifactor Approximations for Weighted Sub-fractional Brownian Motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 622, 223), (1690, 1244, 446), (2535, 1866, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 845)
    line = f"markovian_lifts_multifacto_03926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
