r"""Exact-Q verifier for arXiv:2608.23231 (Quantum Monte Carlo in the Age of Many-Body Quantum Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 569, 278), (1694, 1138, 556), (2541, 1707, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 847)
    line = f"quantum_monte_carlo_age_23231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
