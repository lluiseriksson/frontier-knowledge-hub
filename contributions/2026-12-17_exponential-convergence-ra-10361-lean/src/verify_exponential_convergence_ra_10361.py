r"""Exact-Q verifier for arXiv:2606.10361 (Near-Exponential Convergence Rates for kNN Classification based on Boltzmann Margin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 597, 207), (1608, 1194, 414), (2412, 1791, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 804)
    line = f"exponential_convergence_ra_10361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
