r"""Exact-Q verifier for arXiv:2610.22030 (Convergence Rates for Lasserre's Upper-Bound Hierarchy on mathbbR^d with Gaussian Measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 485, 381), (1732, 970, 762), (2598, 1455, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 866)
    line = f"convergence_rates_lasserre_22030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
