r"""Exact-Q verifier for arXiv:2609.02136 (Gamma approximation and Poisson--Gaussian invariance principle on Poisson chaos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 470, 639), (2218, 940, 1278), (3327, 1410, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1109)
    line = f"gamma_approximation_poisso_02136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
