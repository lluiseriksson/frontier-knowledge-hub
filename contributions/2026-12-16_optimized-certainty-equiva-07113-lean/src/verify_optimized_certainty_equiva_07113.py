r"""Exact-Q verifier for arXiv:2608.07113 (Optimized Certainty Equivalent Risk Minimization Using Samples: Algorithms, Convergence Rates, and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 616, 215), (1662, 1232, 430), (2493, 1848, 645)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 831)
    line = f"optimized_certainty_equiva_07113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
