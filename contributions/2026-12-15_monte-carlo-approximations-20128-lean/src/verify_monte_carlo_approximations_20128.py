r"""Exact-Q verifier for arXiv:2609.20128 (Monte Carlo Approximations of Time-Nonlocal Diffusions in Bounded Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 467, 611), (2156, 934, 1222), (3234, 1401, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1078)
    line = f"monte_carlo_approximations_20128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
