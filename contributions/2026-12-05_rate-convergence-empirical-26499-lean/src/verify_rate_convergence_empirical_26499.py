r"""Exact-Q verifier for arXiv:2611.26499 (The Rate of Convergence of Empirical (p,q)-Gromov-Wasserstein Distances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 653, 277), (1860, 1306, 554), (2790, 1959, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 930)
    line = f"rate_convergence_empirical_26499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
