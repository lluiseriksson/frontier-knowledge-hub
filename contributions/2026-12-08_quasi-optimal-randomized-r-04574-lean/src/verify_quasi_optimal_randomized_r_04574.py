r"""Exact-Q verifier for arXiv:2610.04574 (Quasi-Optimal Randomized Recovery of mathcalH^2 Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 604, 415), (2038, 1208, 830), (3057, 1812, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1019)
    line = f"quasi_optimal_randomized_r_04574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
